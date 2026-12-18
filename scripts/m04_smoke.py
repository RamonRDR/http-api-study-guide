"""Fixed M04 examples checked against the Inventory Practice API with urllib and curl.

Each lesson runs in order on a freshly started server, as the lessons ask the
learner to do. Lesson Markdown is never executed; only the commands below are.
"""
import json
from pathlib import Path

from scripts.lesson_smoke import run_module

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "practice-api" / "data" / "inventory.json").read_text(encoding="utf-8"))
PRODUCTS = {p["id"]: p for p in DATA["products"]}
JSON = "application/json"
PROBLEM = "application/problem+json"
SERVER = {"Server": "InventoryPracticeAPI/0.5.0", "Cache-Control": "no-store"}
BASE = "http://127.0.0.1:8080"
NEW = '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}'
CREATED = dict(json.loads(NEW), id=7)
REPLACED = dict(CREATED, priceCents=2790, quantity=20)
PATCHED = dict(REPLACED, quantity=5)
FILES = {}
CURSOR_2 = "eyJmIjoiIiwiayI6WzIsMl19"


def response(status, body=None, media=JSON, headers=None):
    return {"status": status, "mediaType": media if (body is not None or media == PROBLEM) else None,
            "body": body, "headers": dict(SERVER, **(headers or {}))}


def problem(status, title, detail, headers=None):
    return response(status, {"type": "about:blank", "title": title, "status": status,
                             "detail": detail}, PROBLEM, headers)


def listing(ids, **extra):
    items = [PRODUCTS[i] for i in ids]
    return dict({"items": items, "count": len(items)}, **extra)


def page(ids, total, limit, following, offset=None):
    body = listing(ids, total=total, limit=limit, next=following)
    if offset is not None:
        body["offset"] = offset
    headers = {"Link": '<%s>; rel="next"' % following} if following else None
    return response(200, body, headers=headers)


def write(method, url, document, key=None):
    content_type = "application/merge-patch+json" if method == "PATCH" else JSON
    option = "" if method == "POST" else "-X " + method + " "
    idem = "-H 'Idempotency-Key: " + key + "' " if key else ""
    return "curl -i " + option + idem + "-H 'Content-Type: " + content_type + "' -d '" + document + "' " + url


NOT_FOUND_PATH = problem(404, "Not Found", "No resource matches this path.")
NOT_FOUND_ID = problem(404, "Not Found", "No product has this id.")
SORT_RULE = ("Parameter sort must be one of id, sku, name, priceCents, quantity, "
             "optionally prefixed with - for descending order.")
POST_CMD = write("POST", BASE + "/products", NEW)
PUT_CMD = write("PUT", BASE + "/products/7", json.dumps(
    {k: REPLACED[k] for k in ("sku", "name", "category", "priceCents", "quantity")}, separators=(",", ":")))
PATCH_CMD = write("PATCH", BASE + "/products/7", '{"quantity":5}')
KEY_CMD = write("POST", BASE + "/products", NEW, "order-2026-0001")
KEY_CHANGED_CMD = write("POST", BASE + "/products", NEW.replace(":25}", ":30}"), "order-2026-0001")
KEY_BAD_CMD = write("POST", BASE + "/products", NEW, "order 1")

LESSONS = (
    ("m04.rest-principles", (
        ("curl -i " + BASE + "/products/1", response(200, PRODUCTS[1])),
        ("curl -i -X OPTIONS " + BASE + "/products", response(204, headers={"Allow": "GET, HEAD, POST, OPTIONS"})),
        ("curl -i '" + BASE + "/products?limit=2'", page([1, 2], 6, 2, "/products?limit=2&cursor=" + CURSOR_2)),
    )),
    ("m04.resources-and-uris", (
        ("curl -i " + BASE + "/products", response(200, listing([1, 2, 3, 4, 5, 6]))),
        ("curl -i " + BASE + "/products/3", response(200, PRODUCTS[3])),
        ("curl -i '" + BASE + "/products?category=storage'", response(200, listing([3, 4]))),
        ("curl -i " + BASE + "/products/", NOT_FOUND_PATH),
        ("curl -i " + BASE + "/product/3", NOT_FOUND_PATH),
    )),
    ("m04.crud-mapping", (
        (POST_CMD, response(201, CREATED, headers={"Location": "/products/7"})),
        ("curl -i " + BASE + "/products/7", response(200, CREATED)),
        (PUT_CMD, response(200, REPLACED)),
        (PATCH_CMD, response(200, PATCHED)),
        ("curl -i -X DELETE " + BASE + "/products/7", response(204)),
        ("curl -i " + BASE + "/products/7", NOT_FOUND_ID),
    )),
    ("m04.representations", (
        ("curl -i " + BASE + "/products/2", response(200, PRODUCTS[2])),
        ("curl -i '" + BASE + "/products?q=box'", response(200, listing([3, 4]))),
        ("curl -i " + BASE + "/health", response(200, {"status": "ok", "apiVersion": "0.5.0"})),
    )),
    ("m04.pagination", (
        ("curl -i '" + BASE + "/products?limit=2'", page([1, 2], 6, 2, "/products?limit=2&cursor=" + CURSOR_2)),
        ("curl -i '" + BASE + "/products?limit=2&cursor=" + CURSOR_2 + "'",
         page([3, 4], 6, 2, "/products?limit=2&cursor=eyJmIjoiIiwiayI6WzQsNF19")),
        ("curl -i '" + BASE + "/products?limit=2&offset=2'", page([3, 4], 6, 2, "/products?limit=2&offset=4", 2)),
        ("curl -i '" + BASE + "/products?limit=2&offset=4'", page([5, 6], 6, 2, None, 4)),
        ("curl -i '" + BASE + "/products?limit=101'",
         problem(400, "Bad Request", "Parameter limit must be an integer from 1 to 100.")),
    )),
    ("m04.filtering-sorting", (
        ("curl -i '" + BASE + "/products?category=tools'", response(200, listing([5, 6]))),
        ("curl -i '" + BASE + "/products?minPriceCents=1000&maxPriceCents=3000'", response(200, listing([1, 2, 4]))),
        ("curl -i '" + BASE + "/products?sort=-priceCents&limit=2'",
         page([6, 5], 6, 2, "/products?sort=-priceCents&limit=2&cursor="
              "eyJmIjoic29ydD0tcHJpY2VDZW50cyIsImsiOlszOTkwLDVdfQ")),
        ("curl -i '" + BASE + "/products?category=cables&sort=name'", response(200, listing([2, 1]))),
        ("curl -i '" + BASE + "/products?sort=price'", problem(400, "Bad Request", SORT_RULE)),
    )),
    ("m04.error-design", (
        ("curl -i " + BASE + "/products/99", NOT_FOUND_ID),
        ("curl -i -X DELETE " + BASE + "/products",
         problem(405, "Method Not Allowed", "This resource does not support DELETE.",
                 {"Allow": "GET, HEAD, POST, OPTIONS"})),
        ("curl -i '" + BASE + "/products?limit=abc'",
         problem(400, "Bad Request", "Parameter limit must be an integer from 1 to 100.")),
        (write("PATCH", BASE + "/products/1", '{"priceCents":-5}'),
         problem(422, "Unprocessable Content", "Field priceCents must be an integer from 0 to 100000000.")),
    )),
    ("m04.versioning", (
        ("curl -i " + BASE + "/health", response(200, {"status": "ok", "apiVersion": "0.5.0"})),
        ("curl -i " + BASE + "/products/1", response(200, PRODUCTS[1])),
    )),
    ("m04.idempotency-keys", (
        (KEY_CMD, response(201, CREATED, headers={"Location": "/products/7"})),
        (KEY_CMD, response(201, CREATED, headers={"Location": "/products/7", "Idempotent-Replayed": "true"})),
        (KEY_CHANGED_CMD, problem(422, "Unprocessable Content",
                                  "This Idempotency-Key was already used with a different request.")),
        (KEY_BAD_CMD, problem(400, "Bad Request", "Idempotency-Key must be 1 to 255 visible ASCII characters.")),
        ("curl -i '" + BASE + "/products?q=crimper'", response(200, {"items": [CREATED], "count": 1})),
    )),
)


def run(require_curl=None):
    return run_module("M04", LESSONS, FILES, require_curl)


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
