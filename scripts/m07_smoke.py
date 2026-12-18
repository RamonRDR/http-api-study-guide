"""Fixed M07 examples checked against the Inventory Practice API.

Each lesson's curl commands run in order on a freshly started server, with
urllib and curl. The Python client of the urllib lesson and the contract
checker runs of the OpenAPI lessons are executed too, each on a fresh server,
and their output must match the text the lessons print. Lesson Markdown is
never executed; PowerShell and browser steps are not run here.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from scripts.http_smoke import TIMEOUT
from scripts.lesson_smoke import run_module
from scripts.practice_api_smoke import load_api

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "practice-api" / "data" / "inventory.json").read_text(encoding="utf-8"))
OPENAPI = json.loads((ROOT / "practice-api" / "openapi.json").read_text(encoding="utf-8"))
PRODUCTS = {p["id"]: p for p in DATA["products"]}
JSON = "application/json"
PROBLEM = "application/problem+json"
SERVER = {"Server": "InventoryPracticeAPI/0.8.0", "Cache-Control": "no-store"}
BASE = "http://127.0.0.1:8080"
FILES = {}
NEW_PRODUCT = '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}'


def response(status, body=None, media=JSON, headers=None):
    return {"status": status, "mediaType": media if (body is not None or media == PROBLEM) else None,
            "body": body, "headers": dict(SERVER, **(headers or {}))}


def problem(status, title, detail, headers=None):
    return response(status, {"type": "about:blank", "title": title, "status": status,
                             "detail": detail}, PROBLEM, headers)


NOT_FOUND = problem(404, "Not Found", "No product has this id.")
CATALOG = {"catalog": "winter-2026", "categories": [c["id"] for c in DATA["categories"]]}
CATALOG_HEADERS = {"Cache-Control": "public, max-age=300", "ETag": '"catalog-v1"',
                   "Last-Modified": "Tue, 01 Dec 2026 09:00:00 GMT"}
FIRST_TWO = {"items": [PRODUCTS[1], PRODUCTS[2]], "count": 2, "total": 6, "limit": 2,
             "next": "/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19"}
PAGE_HEADERS = {"Link": '</products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"'}

LESSONS = (
    ("m07.curl-in-depth", (
        ("curl -s " + BASE + "/products/1", response(200, PRODUCTS[1])),
        ("curl -sS -o product.json -w '%{http_code} %{content_type}\\n' " + BASE + "/products/1",
         response(200, PRODUCTS[1])),
        ("curl -sS --fail " + BASE + "/products/99", NOT_FOUND),
        ("curl -s -X PATCH --json '{\"quantity\":30}' " + BASE + "/products/1",
         response(200, dict(PRODUCTS[1], quantity=30))),
        ("curl -v " + BASE + "/health", response(200, {"status": "ok", "apiVersion": "0.8.0"})),
    )),
    ("m07.powershell-clients", (
        ("curl -s " + BASE + "/products/1", response(200, PRODUCTS[1])),
        ("curl -i " + BASE + "/products/99", NOT_FOUND),
        ("curl -s --json '" + NEW_PRODUCT + "' " + BASE + "/products",
         response(201, dict(json.loads(NEW_PRODUCT), id=7), headers={"Location": "/products/7"})),
    )),
    ("m07.python-urllib", ()),
    ("m07.browser-devtools", (
        ("curl -i '" + BASE + "/lab/cache/catalog'", response(200, CATALOG, headers=CATALOG_HEADERS)),
        ("curl -i '" + BASE + "/lab/cache/catalog' -H 'If-None-Match: \"catalog-v1\"'",
         response(304, headers=CATALOG_HEADERS)),
        ("curl -s '" + BASE + "/products?limit=2'", response(200, FIRST_TWO, headers=PAGE_HEADERS)),
    )),
    ("m07.openapi-reading", (
        ("curl -s -o openapi.json " + BASE + "/openapi.json", response(200, OPENAPI)),
        ("curl -i " + BASE + "/products/99", NOT_FOUND),
    )),
    ("m07.openapi-writing", (
        ("curl -i " + BASE + "/lab/settings",
         response(200, {"lowStockThreshold": 5}, headers={"Cache-Control": "no-cache", "ETag": '"settings-v1"'})),
    )),
    ("m07.contract-testing", (
        ("curl -s " + BASE + "/products/1", response(200, PRODUCTS[1])),
    )),
    ("m07.other-api-styles", (
        ("curl -s '" + BASE + "/products?limit=2'", response(200, FIRST_TWO, headers=PAGE_HEADERS)),
        ("curl -s " + BASE + "/products/1", response(200, PRODUCTS[1])),
    )),
)

# The complete client the urllib lesson prints; the smoke replaces the port only.
CLIENT = '''import json
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

BASE = "http://127.0.0.1:8080"
opener = build_opener(ProxyHandler({}))  # local practice: ignore proxy settings


def call(method, path, body=None):
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = Request(BASE + path, data=data, method=method, headers=headers)
    try:
        with opener.open(request, timeout=5) as response:
            raw = response.read()
            return response.status, json.loads(raw) if raw else None
    except HTTPError as error:  # 4xx and 5xx arrive as exceptions
        with error:
            return error.code, json.loads(error.read())


status, product = call("GET", "/products/1")
print(status, product["name"], product["quantity"])
status, problem = call("GET", "/products/99")
print(status, problem["detail"])
status, created = call("POST", "/products", {"sku": "TOL-003", "name": "Cable crimper",
                                             "category": "tools", "priceCents": 2990, "quantity": 25})
print(status, created["id"], created["name"])
status, _ = call("DELETE", "/products/%d" % created["id"])
print(status)
'''
CLIENT_OUTPUT = "200 USB-C cable 1 m 120\n404 No product has this id.\n201 7 Cable crimper\n204\n"

# The contract the writing lesson builds for /lab/settings.
SETTINGS_CONTRACT = {
    "openapi": "3.1.0",
    "info": {"title": "Practice settings", "version": "1.0.0"},
    "paths": {
        "/lab/settings": {
            "get": {
                "summary": "Read the settings and their ETag.",
                "responses": {
                    "200": {"description": "Current settings.",
                            "headers": {"ETag": {"schema": {"type": "string"}}},
                            "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Settings"}}}},
                    "304": {"description": "Unchanged since the ETag sent in If-None-Match."},
                },
            },
            "put": {
                "summary": "Replace the settings if nobody changed them since your GET.",
                "parameters": [{"name": "If-Match", "in": "header", "required": True,
                                "schema": {"type": "string"}}],
                "requestBody": {"required": True, "content": {
                    "application/json": {"schema": {"$ref": "#/components/schemas/Settings"}}}},
                "responses": {
                    "200": {"description": "Saved; a new ETag is returned.",
                            "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Settings"}}}},
                    "412": {"$ref": "#/components/responses/Problem"},
                    "422": {"$ref": "#/components/responses/Problem"},
                    "428": {"$ref": "#/components/responses/Problem"},
                },
            },
        },
    },
    "components": {
        "schemas": {
            "Settings": {"type": "object", "required": ["lowStockThreshold"], "additionalProperties": False,
                         "properties": {"lowStockThreshold": {"type": "integer", "minimum": 0, "maximum": 1000}}},
            "Problem": {"type": "object", "required": ["type", "title", "status", "detail"],
                        "properties": {"type": {"type": "string"}, "title": {"type": "string"},
                                       "status": {"type": "integer"}, "detail": {"type": "string"}}},
        },
        "responses": {"Problem": {"description": "An RFC 9457 problem.",
                                  "content": {"application/problem+json": {"schema": {"$ref": "#/components/schemas/Problem"}}}}},
    },
}


def drifted():
    """The contract-testing lesson's edit: priceCents documented as a string."""
    contract = json.loads(json.dumps(OPENAPI))
    contract["components"]["schemas"]["Product"]["properties"]["priceCents"]["type"] = "string"
    return contract


# (label, contract; None means the default practice-api/openapi.json)
CHECKS = (("contract", None), ("settings", SETTINGS_CONTRACT), ("drifted", drifted()))


def run_script(code_or_args, port, contract=None):
    """Run the client or the contract checker with this Python, isolated from the working directory."""
    with tempfile.TemporaryDirectory() as tmp:
        if isinstance(code_or_args, str):
            path = Path(tmp) / "client.py"
            path.write_text(code_or_args.replace(":8080", ":%d" % port), encoding="utf-8")
            args = [str(path)]
        else:
            args = [str(ROOT / "practice-api" / "contract_check.py"), "--base", "http://127.0.0.1:%d" % port]
            if contract is not None:
                path = Path(tmp) / "contract.json"
                path.write_text(json.dumps(contract), encoding="utf-8")
                args += ["--contract", str(path)]
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        result = subprocess.run([sys.executable, "-I"] + args, capture_output=True, text=True, encoding="utf-8",
                                timeout=TIMEOUT * 3, env=env, cwd=tmp)
    return result.returncode, result.stdout.replace("\r\n", "\n"), result.stderr


def script_outputs():
    """Run the Python client and each contract check on a fresh server; return {label: (exit code, stdout)}."""
    api = load_api()
    outputs = {}
    for label, job in [("client", CLIENT)] + list(CHECKS):
        server, thread = api.start_in_thread()
        try:
            if label == "client":
                code, out, err = run_script(job, server.server_address[1])
            else:
                code, out, err = run_script(None, server.server_address[1], job)
            outputs[label] = (code, out, err)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(TIMEOUT)
    return outputs


CONTRACT_OUTPUT = """PASS GET /health -> 200 application/json
PASS GET /products -> 200 application/json
PASS GET /products?limit=2 -> 200 application/json
PASS GET /products/1 -> 200 application/json
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
SKIP GET /lab/settings: not in the contract
SKIP PUT /lab/settings: not in the contract
Checked 9 requests: 7 passed, 0 failed, 2 skipped.
"""
SETTINGS_OUTPUT = """SKIP GET /health: not in the contract
SKIP GET /products: not in the contract
SKIP GET /products?limit=2: not in the contract
SKIP GET /products/1: not in the contract
SKIP GET /products/99: not in the contract
SKIP GET /products?sort=price: not in the contract
SKIP POST /products: not in the contract
PASS GET /lab/settings -> 200 application/json
PASS PUT /lab/settings -> 428 application/problem+json
Checked 9 requests: 2 passed, 0 failed, 7 skipped.
"""
DRIFTED_OUTPUT = """PASS GET /health -> 200 application/json
FAIL GET /products -> 200: $: matches none of 2 oneOf schemas; closest: $.items[0].priceCents: expected string
FAIL GET /products?limit=2 -> 200: $: matches none of 2 oneOf schemas; closest: $.items[0].priceCents: expected string
FAIL GET /products/1 -> 200: $.priceCents: expected string
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
SKIP GET /lab/settings: not in the contract
SKIP PUT /lab/settings: not in the contract
Checked 9 requests: 4 passed, 3 failed, 2 skipped.
"""
EXPECTED = {"client": (0, CLIENT_OUTPUT), "contract": (0, CONTRACT_OUTPUT), "settings": (0, SETTINGS_OUTPUT),
            "drifted": (1, DRIFTED_OUTPUT)}


def run(require_curl=None):
    failures = run_module("M07", LESSONS, FILES, require_curl)
    script_failures = 0
    for label, (code, out, err) in script_outputs().items():
        want_code, want_out = EXPECTED[label]
        problems = []
        if code != want_code:
            problems.append("exit code %d != %d" % (code, want_code))
        if out != want_out:
            problems.append("output differs: " + repr(out[:300]))
        if err:
            problems.append("stderr: " + err.strip()[:200])
        script_failures += bool(problems)
        print(("FAIL " if problems else "PASS ") + "script " + label + ("; " + "; ".join(problems) if problems else ""))
    print("M07 scripts: %d runs, %d failures." % (len(EXPECTED), script_failures))
    return failures + script_failures


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
