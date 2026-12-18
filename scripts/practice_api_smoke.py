"""Fixed contract cases for the Inventory Practice API, checked with urllib and curl.

Only the cases in tests/fixtures/practice-api/contract-cases.json are run.
The server is started in-process on 127.0.0.1 with an ephemeral port.
"""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from scripts.http_smoke import TIMEOUT, curl_name, curl_version, media_type

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "practice-api" / "inventory_api.py"
CASES = ROOT / "tests" / "fixtures" / "practice-api" / "contract-cases.json"
CONTRACT_VERSION = "0.3.0"


def load_api():
    spec = importlib.util.spec_from_file_location("inventory_api", SERVER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_cases(path=CASES):
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("contractVersion") != CONTRACT_VERSION:
        raise ValueError("unsupported contract cases version")
    return data["cases"]


def check(case, status, headers, body):
    problems = []
    if status != case["status"]:
        problems.append("status %r != %r" % (status, case["status"]))
    if media_type(headers.get("content-type")) != (case["mediaType"] or ""):
        problems.append("media type %r != %r" % (headers.get("content-type"), case["mediaType"]))
    for name, value in case.get("headers", {}).items():
        if headers.get(name.lower()) != value:
            problems.append("header %s %r != %r" % (name, headers.get(name.lower()), value))
    if case["body"] is None:
        if body:
            problems.append("unexpected body")
    else:
        try:
            parsed = json.loads(body.decode("utf-8"))
        except (UnicodeError, ValueError):
            problems.append("body is not UTF-8 JSON")
        else:
            if json.dumps(parsed, sort_keys=True) != json.dumps(case["body"], sort_keys=True):
                problems.append("body mismatch")
    return problems


def request_body(case):
    body = case.get("requestBody")
    return None if body is None else body.encode("utf-8")


class NoRedirect(HTTPRedirectHandler):
    """Report 3xx responses as they are, like curl without --location."""

    def redirect_request(self, *args, **kwargs):
        return None


def urllib_call(url, case):
    handlers = [ProxyHandler({})] + ([] if case.get("follow") else [NoRedirect()])
    opener = build_opener(*handlers)
    request = Request(url + case["path"], data=request_body(case), method=case["method"],
                      headers=case.get("requestHeaders", {}))
    try:
        with opener.open(request, timeout=TIMEOUT) as response:
            headers = {k.lower(): v for k, v in response.headers.items()}
            return response.status, headers, response.read()
    except HTTPError as error:
        with error:
            headers = {k.lower(): v for k, v in error.headers.items()}
            return error.code, headers, error.read()


def parse_header_dump(text):
    """Parse the last header block (curl --location dumps one per response)."""
    blocks = [block for block in text.replace("\r\n", "\n").split("\n\n") if block.strip()]
    headers = {}
    for line in (blocks[-1] if blocks else "").splitlines()[1:]:
        if ":" in line:
            name, value = line.split(":", 1)
            headers[name.strip().lower()] = value.strip()
    return headers


def curl_call(executable, url, case):
    with tempfile.TemporaryDirectory() as tmp:
        body_file = Path(tmp) / "body"
        header_file = Path(tmp) / "headers"
        command = [executable, "--silent", "--show-error", "--noproxy", "*",
                   "--max-time", str(TIMEOUT), "--output", str(body_file),
                   "--dump-header", str(header_file), "--write-out", "%{http_code}"]
        if case["method"] == "HEAD":
            command += ["--head"]
        elif case["method"] != "GET" or not case.get("follow"):
            # With --location, an explicit --request GET would also be kept
            # after a 303; leave GET implicit so curl follows like a browser.
            command += ["--request", case["method"]]
        if case.get("follow"):
            command += ["--location"]
        for name, value in case.get("requestHeaders", {}).items():
            command += ["--header", name + ": " + value]
        if case.get("requestBody") is not None:
            request_file = Path(tmp) / "request"
            request_file.write_bytes(request_body(case))
            command += ["--data-binary", "@" + str(request_file)]
        result = subprocess.run(command + [url + case["path"]], capture_output=True, text=True,
                                timeout=TIMEOUT + 5, check=True)
        headers = parse_header_dump(header_file.read_text(encoding="latin-1"))
        body = b"" if case["method"] == "HEAD" else (body_file.read_bytes() if body_file.exists() else b"")
    return int(result.stdout), headers, body


def run(require_curl=None):
    if require_curl is None:
        require_curl = os.environ.get("HTTP_SMOKE_REQUIRE_CURL") == "1"
    api = load_api()
    cases = load_cases()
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
    failures = 0
    for name, call in clients:
        # A fresh server per client: every run starts from the same data.
        server, thread = api.start_in_thread()
        try:
            for case in cases:
                problems = check(case, *call(server.url, case))
                label = "%s %s %s %s -> %d" % (name, case["name"], case["method"], case["path"], case["status"])
                print(("FAIL " if problems else "PASS ") + label + ("; " + "; ".join(problems) if problems else ""))
                failures += bool(problems)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(TIMEOUT)
    print("Practice API %s: %d cases, %d failures." % (api.API_VERSION, len(clients) * len(cases), failures))
    return failures


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
