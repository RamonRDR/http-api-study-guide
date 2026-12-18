"""Fixed M00 examples checked against the Inventory Practice API. Not a compatibility certification.

Runs only the curl commands published in M00, rewritten to an ephemeral port,
with urllib and curl, plus the URL breakdown, the server start-up banner and
the curl version check. Lesson Markdown is never executed; only the cases
below are.
"""
import json
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
import subprocess
import sys
from urllib.parse import urlsplit

from scripts.http_smoke import TIMEOUT, curl_name, curl_version
from scripts.practice_api_smoke import check, curl_call, load_api, urllib_call

ROOT = Path(__file__).resolve().parents[1]
LESSON_BASE = "http://127.0.0.1:8080"
DATA = ROOT / "practice-api" / "data" / "inventory.json"
ALLOWED_FLAGS = {"-i": None, "-v": None, "-I": "HEAD"}

URL_EXAMPLE = "http://127.0.0.1:8080/products/1?view=summary#price"
URL_PARTS = {"scheme": "http", "hostname": "127.0.0.1", "port": 8080,
             "path": "/products/1", "query": "view=summary", "fragment": "price"}
BANNER = re.compile(r"Inventory Practice API 0\.6\.0 listening on http://127\.0\.0\.1:([0-9]+) \(Ctrl\+C to stop\)")
LESSON_BANNER = "Inventory Practice API 0.6.0 listening on http://127.0.0.1:8080 (Ctrl+C to stop)"


def products():
    return json.loads(DATA.read_text(encoding="utf-8"))["products"]


def problem(detail):
    return {"type": "about:blank", "title": "Not Found", "status": 404, "detail": detail}


def cases():
    items = products()
    server = {"Server": "InventoryPracticeAPI/0.6.0", "Cache-Control": "no-store"}
    return (
        {"command": "curl http://127.0.0.1:8080/health", "status": 200,
         "mediaType": "application/json", "body": {"status": "ok", "apiVersion": "0.6.0"},
         "headers": dict(server, **{"Content-Length": "36"})},
        {"command": "curl http://127.0.0.1:8080/products", "status": 200,
         "mediaType": "application/json", "body": {"items": items, "count": 6}, "headers": server},
        {"command": "curl -i http://127.0.0.1:8080/products/1", "status": 200,
         "mediaType": "application/json", "body": items[0],
         "headers": dict(server, **{"Content-Length": "102"})},
        {"command": "curl -i http://127.0.0.1:8080/products/999", "status": 404,
         "mediaType": "application/problem+json", "body": problem("No product has this id."),
         "headers": server},
        {"command": "curl -v http://127.0.0.1:8080/products/2", "status": 200,
         "mediaType": "application/json", "body": items[1],
         "headers": dict(server, **{"Content-Length": "100"})},
        {"command": "curl -I http://127.0.0.1:8080/health", "status": 200,
         "mediaType": "application/json", "body": None,
         "headers": dict(server, **{"Content-Length": "36"})},
    )


def parse_command(command):
    """Map a published curl command to (method, path); reject anything else."""
    words = shlex.split(command)
    if not words or words[0] not in ("curl", "curl.exe"):
        raise ValueError("not a curl command: " + command)
    method = "GET"
    for flag in words[1:-1]:
        if flag not in ALLOWED_FLAGS:
            raise ValueError("unsupported option in M00 example: " + flag)
        method = ALLOWED_FLAGS[flag] or method
    url = words[-1]
    if not url.startswith(LESSON_BASE + "/"):
        raise ValueError("M00 examples must target " + LESSON_BASE + ": " + command)
    return method, url[len(LESSON_BASE):]


def normalized(command):
    words = shlex.split(command)
    return " ".join(["curl"] + words[1:])


def check_url():
    parts = urlsplit(URL_EXAMPLE)
    actual = {name: getattr(parts, name) for name in URL_PARTS}
    if actual != URL_PARTS:
        raise RuntimeError("URL breakdown mismatch: %r" % actual)
    print("PASS url-anatomy " + URL_EXAMPLE)


def check_banner():
    process = subprocess.Popen([sys.executable, str(ROOT / "practice-api" / "inventory_api.py"),
                                "--port", "0", "--quiet"],
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        line = process.stdout.readline().strip()
    finally:
        process.terminate()
        process.communicate(timeout=TIMEOUT)
    match = BANNER.fullmatch(line)
    if not match or line.replace(match[1], "8080", 1) != LESSON_BANNER:
        raise RuntimeError("unexpected start-up banner: %r" % line)
    print("PASS practice-api-banner")


def run(require_curl=None):
    if require_curl is None:
        require_curl = os.environ.get("HTTP_SMOKE_REQUIRE_CURL") == "1"
    print("M00 OS: " + platform.platform())
    print("M00 Python: " + platform.python_version())
    check_url()
    check_banner()
    found = shutil.which(curl_name())
    executable = str(Path(found).resolve()) if found else None
    clients = [("urllib", urllib_call)]
    if executable:
        version = curl_version(executable)
        if not version.startswith("curl "):
            raise RuntimeError("unexpected curl --version output: " + version)
        print("PASS curl-version " + version)
        clients.append(("curl", lambda url, case: curl_call(executable, url, case)))
    elif require_curl:
        raise RuntimeError(curl_name() + " not found but required")
    else:
        print("curl: unverified (" + curl_name() + " not found)")
    api = load_api()
    failures = 0
    for name, call in clients:
        server, thread = api.start_in_thread()
        try:
            for case in cases():
                method, path = parse_command(case["command"])
                request = dict(case, method=method, path=path)
                problems = check(request, *call(server.url, request))
                print(("FAIL " if problems else "PASS ") + "%s %s -> %d" % (name, case["command"], case["status"])
                      + ("; " + "; ".join(problems) if problems else ""))
                failures += bool(problems)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(TIMEOUT)
    print("M00 examples: %d request checks, %d failures." % (len(clients) * len(cases()), failures))
    print("Only fixed M00 commands tested; installers, shells and other clients remain unverified.")
    return failures


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
