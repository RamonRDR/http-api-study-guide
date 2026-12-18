"""Fixed contract cases for the Inventory Practice API, checked with urllib and curl.

Only the cases in tests/fixtures/practice-api/contract-cases.json are run.
The server is started in-process on 127.0.0.1 with an ephemeral port.
"""
import gzip
import importlib.util
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from scripts.http_smoke import TIMEOUT, curl_name, curl_version, media_type

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "practice-api" / "inventory_api.py"
CASES = ROOT / "tests" / "fixtures" / "practice-api" / "contract-cases.json"
CONTRACT_VERSION = "0.8.0"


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
    if body is None and case.get("fail") and status >= 400:
        pass  # curl --fail stops before writing an error body; its exit code is checked instead
    elif case["body"] is None:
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


BOUNDARY = "practice-api-smoke-boundary"


def request_body(case):
    """Bytes urllib sends. A case has at most one of requestBody and form."""
    if case.get("form") is not None:
        return multipart_body(case["form"])
    body = case.get("requestBody")
    return None if body is None else body.encode(case.get("requestEncoding", "utf-8"))


def multipart_body(parts):
    """multipart/form-data with a fixed boundary; field names and file names
    are sent as raw UTF-8, as curl does (RFC 7578)."""
    out = []
    for part in parts:
        disposition = 'form-data; name="%s"' % part["name"]
        if "file" in part:
            disposition += '; filename="%s"' % part["file"]
        out.append("--" + BOUNDARY + "\r\nContent-Disposition: " + disposition + "\r\n")
        if "file" in part:
            out.append("Content-Type: " + part["type"] + "\r\n")
        out.append("\r\n" + part.get("value", part.get("content", "")) + "\r\n")
    out.append("--" + BOUNDARY + "--\r\n")
    return "".join(out).encode("utf-8")


# What urllib sends for curl --compressed; curl sends its own list, which always includes gzip.
COMPRESSED = "deflate, gzip"
CURL_TIMED_OUT = 28
CURL_HTTP_ERROR = 22  # curl --fail and a status of 400 or more


def request_headers(case):
    headers = dict(case.get("requestHeaders", {}))
    if case.get("compressed"):
        headers["Accept-Encoding"] = COMPRESSED
    if case.get("form") is not None:
        headers["Content-Type"] = "multipart/form-data; boundary=" + BOUNDARY
    return headers


class NoRedirect(HTTPRedirectHandler):
    """Report 3xx responses as they are, like curl without --location."""

    def redirect_request(self, *args, **kwargs):
        return None


def decoded(case, headers, body):
    """Decompress like curl --compressed does; other bodies are returned as sent."""
    if case.get("compressed") and headers.get("content-encoding") == "gzip" and body:
        return gzip.decompress(body)
    return body


def urllib_call(url, case):
    """Return (status, headers, body); status 0 means the request timed out (curl exit 28)."""
    handlers = [ProxyHandler({})] + ([] if case.get("follow") else [NoRedirect()])
    opener = build_opener(*handlers)
    request = Request(url + case["path"], data=request_body(case), method=case["method"],
                      headers=request_headers(case))
    try:
        with opener.open(request, timeout=case.get("maxTime", TIMEOUT)) as response:
            headers = {k.lower(): v for k, v in response.headers.items()}
            return response.status, headers, decoded(case, headers, response.read())
    except HTTPError as error:
        with error:
            headers = {k.lower(): v for k, v in error.headers.items()}
            return error.code, headers, decoded(case, headers, error.read())
    except (TimeoutError, socket.timeout):
        return 0, {}, b""
    except URLError as error:
        if isinstance(error.reason, (TimeoutError, socket.timeout)):
            return 0, {}, b""
        raise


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
                   "--max-time", str(case.get("maxTime", TIMEOUT)), "--output", str(body_file),
                   "--dump-header", str(header_file), "--write-out", "%{http_code}"]
        if case["method"] == "HEAD":
            command += ["--head"]
        elif case["method"] != "GET" or not case.get("follow"):
            # With --location, an explicit --request GET would also be kept
            # after a 303; leave GET implicit so curl follows like a browser.
            command += ["--request", case["method"]]
        if case.get("follow"):
            command += ["--location"]
        if case.get("compressed"):
            command += ["--compressed"]
        if case.get("fail"):
            command += ["--fail"]
        for name, value in case.get("requestHeaders", {}).items():
            command += ["--header", name + ": " + value]
        if case.get("requestBody") is not None:
            request_file = Path(tmp) / "request"
            request_file.write_bytes(request_body(case))
            command += ["--data-binary", "@" + str(request_file)]
        for index, part in enumerate(case.get("form") or ()):
            # curl builds the multipart body itself, with its own boundary.
            if "file" in part:
                folder = Path(tmp) / ("part%d" % index)
                folder.mkdir()
                (folder / part["file"]).write_bytes(part["content"].encode("utf-8"))
                command += ["--form", "%s=@%s;type=%s" % (part["name"], folder / part["file"], part["type"])]
            else:
                command += ["--form-string", part["name"] + "=" + part["value"]]
        result = subprocess.run(command + [url + case["path"]], capture_output=True, text=True,
                                timeout=TIMEOUT + 5)
        if result.returncode == CURL_TIMED_OUT and case.get("maxTime"):
            return 0, {}, b""
        if case.get("fail") and result.returncode == CURL_HTTP_ERROR:
            status = int(result.stdout)
            if status < 400:
                raise RuntimeError("curl --fail reported an error for status %d" % status)
            return status, parse_header_dump(header_file.read_text(encoding="latin-1")), None
        if case.get("fail") and int(result.stdout) >= 400:
            raise RuntimeError("curl --fail did not fail for status " + result.stdout)
        result.check_returncode()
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
