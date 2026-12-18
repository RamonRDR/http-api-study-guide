"""Fixed M08 project validation steps checked against the Inventory Practice API.

Each project's validation commands run in order on a freshly started server,
with urllib and curl. The steps reuse the exact cases already checked for the
lessons they build on, so a project never shows a result the lessons do not.
The contract project's target, a copy of practice-api/openapi.json extended
with the /lab/settings contract from M07, is built here and checked with the
contract checker; learners write their own file. A reference for the sync
project's client runs too. Project Markdown is never executed.
"""
import copy
import json

from scripts import m01_smoke, m02_smoke, m04_smoke, m05_smoke, m06_smoke, m07_smoke
from scripts.http_smoke import TIMEOUT
from scripts.lesson_smoke import run_module
from scripts.practice_api_smoke import load_api

FILES = {}
PRODUCTS = m07_smoke.PRODUCTS
LAST_CURSOR = "eyJmIjoiIiwiayI6WzQsNF19"


def pick(module, lesson, index):
    return dict(module.LESSONS)[lesson][index]


LAST_PAGE = (
    "curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=" + LAST_CURSOR + "'",
    m07_smoke.response(200, {"items": [PRODUCTS[5], PRODUCTS[6]], "count": 2, "total": 6, "limit": 2,
                             "next": None}),
)

PROJECTS = (
    ("m08.inventory-api-explorer", (
        pick(m04_smoke, "m04.representations", 2),
        pick(m04_smoke, "m04.resources-and-uris", 0),
        pick(m04_smoke, "m04.resources-and-uris", 1),
        pick(m01_smoke, "m01.query-strings", 0),
        pick(m01_smoke, "m01.query-strings", 2),
        pick(m04_smoke, "m04.filtering-sorting", 2),
        pick(m04_smoke, "m04.error-design", 0),
    )),
    ("m08.http-message-inspector", (
        pick(m04_smoke, "m04.resources-and-uris", 1),
        pick(m01_smoke, "m01.get-and-head", 1),
        pick(m01_smoke, "m01.message-body", 1),
        pick(m02_smoke, "m02.redirects", 0),
        pick(m06_smoke, "m06.http-caching", 2),
    )),
    ("m08.status-error-triage", (
        pick(m02_smoke, "m02.diagnosing-failures", 0),
        pick(m01_smoke, "m01.query-strings", 3),
        pick(m02_smoke, "m02.client-errors", 0),
        pick(m02_smoke, "m02.client-errors", 1),
        pick(m04_smoke, "m04.error-design", 1),
        pick(m05_smoke, "m05.bearer-tokens", 2),
        pick(m02_smoke, "m02.server-errors", 2),
        pick(m02_smoke, "m02.success-codes", 0),
        pick(m04_smoke, "m04.filtering-sorting", 0),
        pick(m05_smoke, "m05.bearer-tokens", 0),
    )),
    ("m08.inventory-api-contract", (
        pick(m07_smoke, "m07.openapi-reading", 0),
        pick(m06_smoke, "m06.conditional-requests", 2),
        pick(m06_smoke, "m06.conditional-requests", 3),
    )),
    ("m08.paginated-sync-client", (
        pick(m04_smoke, "m04.pagination", 0),
        pick(m04_smoke, "m04.pagination", 1),
        LAST_PAGE,
        pick(m06_smoke, "m06.http-caching", 0),
        pick(m06_smoke, "m06.http-caching", 2),
    )),
    ("m08.secure-access-workflow", (
        pick(m05_smoke, "m05.authn-vs-authz", 0),
        pick(m05_smoke, "m05.authn-vs-authz", 1),
        pick(m05_smoke, "m05.bearer-tokens", 1),
        pick(m05_smoke, "m05.authn-vs-authz", 2),
        pick(m05_smoke, "m05.authn-vs-authz", 3),
        pick(m05_smoke, "m05.api-security-risks", 0),
    )),
    ("m08.resilient-integration", (
        pick(m04_smoke, "m04.idempotency-keys", 0),
        pick(m04_smoke, "m04.idempotency-keys", 1),
        pick(m04_smoke, "m04.idempotency-keys", 2),
        pick(m06_smoke, "m06.timeouts", 1),
        pick(m06_smoke, "m06.retries-backoff", 0),
        pick(m06_smoke, "m06.retries-backoff", 1),
        pick(m06_smoke, "m06.retries-backoff", 2),
        pick(m06_smoke, "m06.webhooks", 0),
        pick(m06_smoke, "m06.webhooks", 1),
    )),
    ("m08.api-review-versioning", (
        pick(m07_smoke, "m07.openapi-reading", 0),
        pick(m04_smoke, "m04.versioning", 0),
        pick(m04_smoke, "m04.versioning", 1),
        pick(m02_smoke, "m02.problem-details", 0),
    )),
)


def full_contract():
    """practice-api/openapi.json extended with the M07 /lab/settings contract: the contract project's target."""
    contract = copy.deepcopy(m07_smoke.OPENAPI)
    settings = m07_smoke.SETTINGS_CONTRACT
    contract["paths"].update(copy.deepcopy(settings["paths"]))
    for group, items in settings["components"].items():
        for name, item in items.items():
            contract.setdefault("components", {}).setdefault(group, {}).setdefault(name, copy.deepcopy(item))
    return contract


CHECK_CMD = "python practice-api/contract_check.py --contract inventory-contract.json"
FULL_OUTPUT = """PASS GET /health -> 200 application/json
PASS GET /products -> 200 application/json
PASS GET /products?limit=2 -> 200 application/json
PASS GET /products/1 -> 200 application/json
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
PASS GET /lab/settings -> 200 application/json
PASS PUT /lab/settings -> 428 application/problem+json
Checked 9 requests: 9 passed, 0 failed, 0 skipped.
"""


SYNC_OUTPUT = "pages: 3\nproducts: 1, 2, 3, 4, 5, 6\ncatalog: not modified (304)\n"
# A reference for the paginated sync project. It is not published: learners
# write their own; it proves the output the project asks for is what this
# server produces when the pages are followed through next.
SYNC_REFERENCE = '''import json
import sys
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

BASE = "http://127.0.0.1:8080"
opener = build_opener(ProxyHandler({}))


def get(path, headers=None):
    try:
        with opener.open(Request(BASE + path, headers=headers or {}), timeout=5) as response:
            return response.status, response.headers, response.read()
    except HTTPError as error:
        with error:
            if error.code != 304:
                sys.exit("unexpected status %d for %s" % (error.code, path))
            return error.code, error.headers, b""


url, pages, ids = "/products?limit=2", 0, []
while url:
    status, headers, body = get(url)
    page = json.loads(body)
    pages += 1
    ids += [item["id"] for item in page["items"]]
    url = page["next"]
status, headers, body = get("/lab/cache/catalog")
etag = headers["ETag"]
status, headers, body = get("/lab/cache/catalog", {"If-None-Match": etag})
print("pages: %d" % pages)
print("products: " + ", ".join(str(i) for i in ids))
print("catalog: " + ("not modified (304)" if status == 304 else "changed (%d)" % status))
'''


def script_output(job):
    api = load_api()
    server, thread = api.start_in_thread()
    try:
        if job == "sync":
            return m07_smoke.run_script(SYNC_REFERENCE, server.server_address[1])
        return m07_smoke.run_script(None, server.server_address[1], full_contract())
    finally:
        server.shutdown()
        server.server_close()
        thread.join(TIMEOUT)


def run(require_curl=None):
    failures = run_module("M08", PROJECTS, FILES, require_curl)
    script_failures = 0
    for job, want in (("contract", FULL_OUTPUT), ("sync", SYNC_OUTPUT)):
        code, out, err = script_output(job)
        problems = []
        if code != 0:
            problems.append("exit code %d != 0" % code)
        if out != want:
            problems.append("output differs: " + repr(out[:300]))
        if err:
            problems.append("stderr: " + err.strip()[:200])
        script_failures += bool(problems)
        print(("FAIL " if problems else "PASS ") + "script " + job + ("; " + "; ".join(problems) if problems else ""))
    print("M08 scripts: 2 runs, %d failures." % script_failures)
    return failures + script_failures


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
