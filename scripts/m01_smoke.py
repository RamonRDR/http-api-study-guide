"""Fixed M01 examples checked against the Inventory Practice API with urllib and curl.

Each lesson runs in order on a freshly started server, as the lessons ask the
learner to do. Lesson Markdown is never executed; only the commands below are.
"""
import json
from pathlib import Path

from scripts.lesson_smoke import run_module

ROOT = Path(__file__).resolve().parents[1]
PRODUCTS = {p["id"]: p for p in json.loads(
    (ROOT / "practice-api" / "data" / "inventory.json").read_text(encoding="utf-8"))["products"]}
JSON = "application/json"
PROBLEM = "application/problem+json"
SERVER = {"Server": "InventoryPracticeAPI/0.3.0", "Cache-Control": "no-store"}

NEW_PRODUCT = '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}'
CREATED = dict(json.loads(NEW_PRODUCT), id=7)
REPLACEMENT = '{"sku":"STO-002","name":"Storage box large","category":"storage","priceCents":1590,"quantity":40}'
REPLACED = dict(json.loads(REPLACEMENT), id=4)
PATCHED = dict(REPLACED, priceCents=1490)
RESTOCKED = dict(PRODUCTS[2], quantity=10)
FILES = {"product.json": NEW_PRODUCT}


def ok(body, headers=None):
    return {"status": 200, "mediaType": JSON, "body": body, "headers": dict(SERVER, **(headers or {}))}


def problem(status, title, detail, headers=None):
    return {"status": status, "mediaType": PROBLEM,
            "body": {"type": "about:blank", "title": title, "status": status, "detail": detail},
            "headers": dict(SERVER, **(headers or {}))}


def no_content(headers=None):
    return {"status": 204, "mediaType": None, "body": None, "headers": dict(SERVER, **(headers or {}))}


def length(body):
    return str(len(json.dumps(body, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")))


COLLECTION_ALLOW = {"Allow": "GET, HEAD, POST, OPTIONS"}
ITEM_ALLOW = {"Allow": "GET, HEAD, PUT, PATCH, DELETE, OPTIONS"}
POST_CMD = "curl -i -H 'Content-Type: application/json' -d '" + NEW_PRODUCT + "' http://127.0.0.1:8080/products"
PUT_CMD = ("curl -i -X PUT -H 'Content-Type: application/json' -d '" + REPLACEMENT
           + "' http://127.0.0.1:8080/products/4")
PATCH_CMD = ("curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{\"priceCents\":1490}'"
             " http://127.0.0.1:8080/products/4")
PUT_PARTIAL_CMD = ("curl -i -X PUT -H 'Content-Type: application/json' -d '{\"quantity\":40}'"
                   " http://127.0.0.1:8080/products/4")
RESTOCK_CMD = ("curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{\"quantity\":10}'"
               " http://127.0.0.1:8080/products/2")

LESSONS = (
    ("m01.message-structure", (
        ("curl -v http://127.0.0.1:8080/products/3",
         ok(PRODUCTS[3], {"Content-Length": length(PRODUCTS[3])})),
    )),
    ("m01.headers", (
        ("curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/5",
         ok(PRODUCTS[5], {"Content-Length": length(PRODUCTS[5])})),
        ("curl -i -H 'User-Agent: inventory-lesson/1.0' http://127.0.0.1:8080/health",
         ok({"status": "ok", "apiVersion": "0.3.0"}, {"Content-Length": "36"})),
    )),
    ("m01.message-body", (
        ("curl -i http://127.0.0.1:8080/products/4",
         ok(PRODUCTS[4], {"Content-Length": length(PRODUCTS[4])})),
        ("curl -i -X OPTIONS http://127.0.0.1:8080/products", no_content(COLLECTION_ALLOW)),
    )),
    ("m01.get-and-head", (
        ("curl -i http://127.0.0.1:8080/products/6",
         ok(PRODUCTS[6], {"Content-Length": length(PRODUCTS[6])})),
        ("curl -I http://127.0.0.1:8080/products/6",
         dict(ok(None, {"Content-Length": length(PRODUCTS[6])}))),
        ("curl -I http://127.0.0.1:8080/products/42",
         dict(problem(404, "Not Found", "No product has this id."), body=None)),
    )),
    ("m01.post", (
        (POST_CMD, dict(ok(CREATED, {"Location": "/products/7"}), status=201)),
        ("curl http://127.0.0.1:8080/products/7", ok(CREATED)),
        (POST_CMD, problem(409, "Conflict", "A product with this sku already exists.")),
    )),
    ("m01.put-and-patch", (
        (PUT_CMD, ok(REPLACED)),
        (PATCH_CMD, ok(PATCHED)),
        (PUT_PARTIAL_CMD, problem(422, "Unprocessable Content", "Missing field: sku.")),
    )),
    ("m01.delete-and-options", (
        ("curl -i -X OPTIONS http://127.0.0.1:8080/products/6", no_content(ITEM_ALLOW)),
        ("curl -i -X DELETE http://127.0.0.1:8080/products/6", no_content()),
        ("curl -i -X DELETE http://127.0.0.1:8080/products/6",
         problem(404, "Not Found", "No product has this id.")),
        ("curl -i -X DELETE http://127.0.0.1:8080/products",
         problem(405, "Method Not Allowed", "This resource does not support DELETE.", COLLECTION_ALLOW)),
    )),
    ("m01.safe-idempotent-cacheable", (
        (RESTOCK_CMD, ok(RESTOCKED)),
        (RESTOCK_CMD, ok(RESTOCKED)),
    )),
    ("m01.query-strings", (
        ("curl 'http://127.0.0.1:8080/products?category=storage'",
         ok({"items": [PRODUCTS[3], PRODUCTS[4]], "count": 2})),
        ("curl 'http://127.0.0.1:8080/products?q=box%20large'",
         ok({"items": [PRODUCTS[4]], "count": 1})),
        ("curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products",
         ok({"items": [PRODUCTS[4]], "count": 1})),
        ("curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'",
         problem(400, "Bad Request", "Parameter category must appear at most once.")),
    )),
)


def run(require_curl=None):
    return run_module("M01", LESSONS, FILES, require_curl)


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
