"""Fixed M02 examples checked against the Inventory Practice API with urllib and curl.

Each lesson runs in order on a freshly started server, as the lessons ask the
learner to do. Lesson Markdown is never executed; only the commands below are.
"""
import json
from pathlib import Path

from scripts.lesson_smoke import run_module

ROOT = Path(__file__).resolve().parents[1]
PRODUCTS = {p["id"]: p for p in json.loads(
    (ROOT / "practice-api" / "data" / "inventory.json").read_text(encoding="utf-8"))["products"]}
LIST = {"items": list(PRODUCTS.values()), "count": 6}
JSON = "application/json"
PROBLEM = "application/problem+json"
SERVER = {"Server": "InventoryPracticeAPI/0.5.0", "Cache-Control": "no-store"}
NEW_PRODUCT = '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}'
CREATED = dict(json.loads(NEW_PRODUCT), id=7)
BAD_SKU = '{"sku":"tool-3","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}'
BASE = "http://127.0.0.1:8080"
FILES = {"product.json": NEW_PRODUCT}


def response(status, body=None, media=JSON, headers=None):
    return {"status": status, "mediaType": media if (body is not None or media == PROBLEM) else None,
            "body": body, "headers": dict(SERVER, **(headers or {}))}


def lab_problem(status, title, headers=None):
    return response(status, {"type": "about:blank", "title": title, "status": status,
                             "detail": "The lab simulated this status code."}, PROBLEM, headers)


def problem(status, title, detail, headers=None):
    return response(status, {"type": "about:blank", "title": title, "status": status,
                             "detail": detail}, PROBLEM, headers)


RETRY = {"Retry-After": "30"}
POST_CMD = "curl -i -H 'Content-Type: application/json' -d '" + NEW_PRODUCT + "' " + BASE + "/products"
BAD_SKU_CMD = "curl -i -H 'Content-Type: application/json' -d '" + BAD_SKU + "' " + BASE + "/products"
TEXT_CMD = "curl -i -H 'Content-Type: text/plain' -d 'hello' " + BASE + "/products"
PUT_PARTIAL_CMD = "curl -i -X PUT -H 'Content-Type: application/json' -d '{\"quantity\":1}' " + BASE + "/products/1"

LESSONS = (
    ("m02.status-code-classes", (
        ("curl -i " + BASE + "/lab/status/200", response(200, {"code": 200, "reason": "OK"})),
        ("curl -i " + BASE + "/lab/status/404", lab_problem(404, "Not Found")),
        ("curl -i " + BASE + "/lab/status/503", lab_problem(503, "Service Unavailable", RETRY)),
    )),
    ("m02.success-codes", (
        ("curl -i " + BASE + "/products/1", response(200, PRODUCTS[1])),
        (POST_CMD, response(201, CREATED, headers={"Location": "/products/7"})),
        ("curl -i " + BASE + "/lab/status/202", response(202, {"code": 202, "reason": "Accepted"})),
        ("curl -i -X DELETE " + BASE + "/products/7", response(204)),
    )),
    ("m02.redirects", (
        ("curl -i " + BASE + "/lab/status/301",
         response(301, headers={"Location": "/products", "Content-Length": "0"})),
        ("curl -L " + BASE + "/lab/status/301", response(200, LIST)),
        ("curl -i " + BASE + "/lab/status/307",
         response(307, headers={"Location": "/products", "Content-Length": "0"})),
    )),
    ("m02.client-errors", (
        (TEXT_CMD, problem(415, "Unsupported Media Type", "Send the body as application/json.")),
        (PUT_PARTIAL_CMD, problem(422, "Unprocessable Content", "Missing field: sku.")),
        ("curl -i " + BASE + "/lab/status/401",
         lab_problem(401, "Unauthorized", {"WWW-Authenticate": 'Bearer realm="practice-api"'})),
        ("curl -i " + BASE + "/lab/status/403", lab_problem(403, "Forbidden")),
        ("curl -i " + BASE + "/lab/status/429", lab_problem(429, "Too Many Requests", RETRY)),
    )),
    ("m02.server-errors", (
        ("curl -i " + BASE + "/lab/status/500", lab_problem(500, "Internal Server Error")),
        ("curl -i " + BASE + "/lab/status/502", lab_problem(502, "Bad Gateway")),
        ("curl -i " + BASE + "/lab/status/503", lab_problem(503, "Service Unavailable", RETRY)),
        ("curl -i " + BASE + "/lab/status/504", lab_problem(504, "Gateway Timeout")),
    )),
    ("m02.problem-details", (
        ("curl -i " + BASE + "/products/999", problem(404, "Not Found", "No product has this id.")),
        (BAD_SKU_CMD, problem(422, "Unprocessable Content",
                              "Field sku must be three capital letters, a hyphen and three digits.")),
    )),
    ("m02.diagnosing-failures", (
        ("curl -i " + BASE + "/product/1", problem(404, "Not Found", "No resource matches this path.")),
        ("curl -i " + BASE + "/products/99", problem(404, "Not Found", "No product has this id.")),
        ("curl -v " + BASE + "/lab/status/502", lab_problem(502, "Bad Gateway")),
    )),
)


def run(require_curl=None):
    return run_module("M02", LESSONS, FILES, require_curl)


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
