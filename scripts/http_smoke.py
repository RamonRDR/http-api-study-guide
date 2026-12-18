"""Fixed loopback HTTP smoke: a standard-library server checked by urllib and curl.

Only the fixed cases below are exercised; no learner content is executed.
The server binds to 127.0.0.1 on an ephemeral port and proxies are bypassed.
"""
import json
import os
from pathlib import Path
import platform
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

HOST = "127.0.0.1"
TIMEOUT = 10
HEALTH = {"status": "ok"}
PROBLEM = {"status": 404, "title": "Not Found", "type": "about:blank"}

# (method, path, expected status, expected media type, expected JSON body or None)
CASES = (
    ("GET", "/health", 200, "application/json", HEALTH),
    ("HEAD", "/health", 200, "application/json", None),
    ("GET", "/missing", 404, "application/problem+json", PROBLEM),
)


def encode(payload):
    return json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    server_version = "HttpApiStudyGuideSmoke/1"
    sys_version = ""

    def _reply(self, include_body):
        if self.path == "/health":
            status, media_type, payload = 200, "application/json", HEALTH
        else:
            status, media_type, payload = 404, "application/problem+json", PROBLEM
        body = encode(payload)
        self.send_response(status)
        self.send_header("Content-Type", media_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if include_body:
            self.wfile.write(body)

    def do_GET(self):
        self._reply(include_body=True)

    def do_HEAD(self):
        self._reply(include_body=False)

    def log_message(self, *args):
        pass  # keep CI logs to the fixed results


class LoopbackServer(ThreadingHTTPServer):
    def server_bind(self):
        # Skip HTTPServer's socket.getfqdn lookup, slow on some macOS setups.
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]


def start_server():
    server = LoopbackServer((HOST, 0), Handler)
    thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
    thread.start()
    return server, thread


def base_url(server):
    host, port = server.server_address[:2]
    if host != HOST:
        raise RuntimeError("server is not bound to loopback: " + str(host))
    return "http://%s:%d" % (HOST, port)


def media_type(value):
    return (value or "").split(";", 1)[0].strip().lower()


def check(case, status, content_type, body):
    method, path, want_status, want_type, want_body = case
    problems = []
    if status != want_status:
        problems.append("status %r != %r" % (status, want_status))
    if media_type(content_type) != want_type:
        problems.append("media type %r != %r" % (content_type, want_type))
    if want_body is None:
        if body:
            problems.append("unexpected body for " + method)
    elif body != encode(want_body):
        problems.append("body %r != %r" % (body, encode(want_body)))
    return problems


def urllib_call(url, case):
    method, path = case[0], case[1]
    opener = build_opener(ProxyHandler({}))  # loopback only, never through a proxy
    request = Request(url + path, method=method)
    try:
        with opener.open(request, timeout=TIMEOUT) as response:
            return response.status, response.headers.get("Content-Type"), response.read()
    except HTTPError as error:
        with error:
            return error.code, error.headers.get("Content-Type"), error.read()


def curl_name(platform_id=sys.platform):
    # Windows PowerShell 5.1 aliases "curl" to Invoke-WebRequest; call the real binary.
    return "curl.exe" if platform_id == "win32" else "curl"


def curl_command(executable, url, case, body_file):
    method, path = case[0], case[1]
    command = [executable, "--silent", "--show-error", "--noproxy", "*",
               "--max-time", str(TIMEOUT), "--output", str(body_file),
               "--write-out", "%{http_code}|%{content_type}"]
    command += ["--head"] if method == "HEAD" else ["--request", method]
    return command + [url + path]


def curl_call(executable, url, case):
    with tempfile.TemporaryDirectory() as tmp:
        body_file = Path(tmp) / "body"
        result = subprocess.run(curl_command(executable, url, case, body_file),
                                capture_output=True, text=True, timeout=TIMEOUT + 5, check=True)
        code, _, content_type = result.stdout.partition("|")
        body = body_file.read_bytes() if body_file.exists() else b""
    if case[0] == "HEAD":
        body = b""  # with --head, curl writes the response headers, not a body
    return int(code), content_type, body


def curl_version(executable):
    result = subprocess.run([executable, "--version"], capture_output=True, text=True,
                            timeout=TIMEOUT, check=True)
    first = result.stdout.splitlines()[0].strip() if result.stdout.strip() else ""
    if not first.startswith("curl "):
        raise RuntimeError("missing curl version evidence")
    return first


def run(require_curl=None):
    if require_curl is None:
        require_curl = os.environ.get("HTTP_SMOKE_REQUIRE_CURL") == "1"
    print("Platform:", platform.platform())
    print("Python:", platform.python_version())
    found = shutil.which(curl_name())
    executable = str(Path(found).resolve()) if found else None
    if executable:
        print("curl:", curl_version(executable))
    elif require_curl:
        raise RuntimeError(curl_name() + " not found but required")
    else:
        print("curl: unverified (" + curl_name() + " not found)")
    clients = [("urllib", urllib_call)]
    if executable:
        clients.append(("curl", lambda url, case: curl_call(executable, url, case)))
    server, thread = start_server()
    failures = 0
    try:
        url = base_url(server)
        for name, call in clients:
            for case in CASES:
                problems = check(case, *call(url, case))
                label = "%s %s %s -> %d" % (name, case[0], case[1], case[2])
                print(("FAIL " if problems else "PASS ") + label + ("; " + "; ".join(problems) if problems else ""))
                failures += bool(problems)
    finally:
        server.shutdown()
        server.server_close()
        thread.join(TIMEOUT)
    total = len(clients) * len(CASES)
    print("HTTP smoke: %d cases, %d failures." % (total, failures))
    return failures


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
