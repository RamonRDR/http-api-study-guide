"""Fixed M06 examples checked against the Inventory Practice API with urllib and curl.

Each lesson runs in order on a freshly started server, as the lessons ask the
learner to do. Lesson Markdown is never executed; only the commands below are.
The webhook secret and the token here are published, fictional practice values.
"""
import json
from pathlib import Path

from scripts.lesson_smoke import run_module

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "practice-api" / "data" / "inventory.json").read_text(encoding="utf-8"))
PRODUCTS = {p["id"]: p for p in DATA["products"]}
JSON = "application/json"
PROBLEM = "application/problem+json"
SERVER = {"Server": "InventoryPracticeAPI/0.8.0", "Cache-Control": "no-store"}
BASE = "http://127.0.0.1:8080"
FILES = {}

LAST_MODIFIED = "Tue, 01 Dec 2026 09:00:00 GMT"
CATALOG = {"catalog": "winter-2026", "categories": [c["id"] for c in DATA["categories"]]}
CATALOG_HEADERS = {"Cache-Control": "public, max-age=300", "ETag": '"catalog-v1"', "Last-Modified": LAST_MODIFIED}
PROFILE = {"user": "learner", "theme": "dark", "language": "en"}
PROFILE_HEADERS = {"Cache-Control": "private, no-cache", "ETag": '"profile-v1"'}
READER = "practice-token-reader"
REPORT = {"report": "stock", "products": [{"id": p["id"], "sku": p["sku"], "name": p["name"],
                                           "quantity": p["quantity"]} for p in DATA["products"]]}
WEBHOOK_BODY = '{"type":"stock.low","productId":3,"quantity":4}'
TAMPERED_BODY = '{"type":"stock.low","productId":3,"quantity":40}'
WEBHOOK_ID, WEBHOOK_TIMESTAMP = "evt_0001", "1798200000"
# HMAC-SHA256 of id.timestamp.body with the public practice secret in practice-api/inventory_api.py.
WEBHOOK_SIGNATURE = "sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f"
TIMED_OUT = {"status": 0, "mediaType": None, "body": None, "headers": {}}


def response(status, body=None, media=JSON, headers=None):
    return {"status": status, "mediaType": media if (body is not None or media == PROBLEM) else None,
            "body": body, "headers": dict(SERVER, **(headers or {}))}


def problem(status, title, detail, headers=None):
    return response(status, {"type": "about:blank", "title": title, "status": status,
                             "detail": detail}, PROBLEM, headers)


def curl(path, *headers, options=(), data=None):
    """curl -i with options, -H headers and an optional -d body, in the order the lessons print them."""
    url = BASE + path
    parts = ["curl -i"] + list(options) + ["-H '" + h + "'" for h in headers]
    if data is not None:
        parts.append("-d '" + data + "'")
    return " ".join(parts + ["'" + url + "'" if "?" in url else url])


def not_modified(headers):
    return response(304, headers=headers)


def settings(value, version):
    return response(200, {"lowStockThreshold": value},
                    headers={"Cache-Control": "no-cache", "ETag": '"settings-v%d"' % version})


def webhook(body, *, signature=WEBHOOK_SIGNATURE):
    headers = ["Content-Type: application/json", "Webhook-Id: " + WEBHOOK_ID, "Webhook-Timestamp: " + WEBHOOK_TIMESTAMP]
    if signature:
        headers.append("Webhook-Signature: " + signature)
    return curl("/lab/webhooks", *headers, data=body)


def trace(request_id, query=None, authorization=None):
    log = {"method": "GET", "path": "/lab/trace", "query": query or {}, "status": 200,
           "authorization": authorization}
    return response(200, {"requestId": request_id, "log": log}, headers={"X-Request-ID": request_id})


JSON_TYPE = "Content-Type: application/json"
UNAVAILABLE = problem(503, "Service Unavailable", "The practice service is temporarily unavailable; retry later.",
                      {"Retry-After": "1"})
VARY = {"Vary": "Accept-Encoding"}

LESSONS = (
    ("m06.http-caching", (
        (curl("/lab/cache/catalog"), response(200, CATALOG, headers=CATALOG_HEADERS)),
        (curl("/products/1"), response(200, PRODUCTS[1])),
        (curl("/lab/cache/catalog", 'If-None-Match: "catalog-v1"'), not_modified(CATALOG_HEADERS)),
    )),
    ("m06.cache-control", (
        (curl("/lab/cache/catalog"), response(200, CATALOG, headers=CATALOG_HEADERS)),
        (curl("/lab/cache/profile"), response(200, PROFILE, headers=PROFILE_HEADERS)),
        (curl("/lab/whoami", "Authorization: Bearer " + READER),
         response(200, {"subject": "reader", "scheme": "Bearer", "scopes": ["read"]})),
    )),
    ("m06.conditional-requests", (
        (curl("/lab/cache/catalog", 'If-None-Match: "catalog-v1"'), not_modified(CATALOG_HEADERS)),
        (curl("/lab/cache/catalog", "If-Modified-Since: " + LAST_MODIFIED), not_modified(CATALOG_HEADERS)),
        (curl("/lab/settings"), settings(5, 1)),
        (curl("/lab/settings", JSON_TYPE, options=["-X PUT"], data='{"lowStockThreshold":8}'),
         problem(428, "Precondition Required", "Send If-Match with the ETag from your last GET.")),
        (curl("/lab/settings", JSON_TYPE, 'If-Match: "settings-v1"', options=["-X PUT"],
              data='{"lowStockThreshold":8}'), settings(8, 2)),
        (curl("/lab/settings", JSON_TYPE, 'If-Match: "settings-v1"', options=["-X PUT"],
              data='{"lowStockThreshold":10}'),
         problem(412, "Precondition Failed", "The settings changed since that ETag; GET them again.",
                 {"ETag": '"settings-v2"'})),
    )),
    ("m06.compression", (
        (curl("/lab/report"), response(200, REPORT, headers=VARY)),
        (curl("/lab/report", options=["--compressed"]),
         response(200, REPORT, headers=dict(VARY, **{"Content-Encoding": "gzip", "Transfer-Encoding": "chunked"}))),
        (curl("/lab/report", "Accept-Encoding: gzip;q=0"), response(200, REPORT, headers=VARY)),
    )),
    ("m06.timeouts", (
        (curl("/lab/slow?delayMs=500"), response(200, {"delayMs": 500})),
        (curl("/lab/slow?delayMs=2500", options=["--max-time 1"]), TIMED_OUT),
        (curl("/lab/slow?delayMs=2500", options=["--max-time 5"]), response(200, {"delayMs": 2500})),
        (curl("/lab/slow?delayMs=9000"),
         problem(400, "Bad Request", "Parameter delayMs must be an integer from 0 to 3000.")),
    )),
    ("m06.retries-backoff", (
        (curl("/lab/flaky"), UNAVAILABLE),
        (curl("/lab/flaky"), UNAVAILABLE),
        (curl("/lab/flaky"), response(200, {"attempt": 3, "message": "Recovered after 2 failed attempts."})),
    )),
    ("m06.webhooks", (
        (webhook(WEBHOOK_BODY), response(200, {"id": WEBHOOK_ID, "type": "stock.low", "duplicate": False})),
        (webhook(WEBHOOK_BODY), response(200, {"id": WEBHOOK_ID, "type": "stock.low", "duplicate": True})),
        (webhook(TAMPERED_BODY), problem(403, "Forbidden", "Webhook signature does not match.")),
        (webhook(WEBHOOK_BODY, signature=None),
         problem(400, "Bad Request",
                 "Send Webhook-Id, Webhook-Timestamp and a Webhook-Signature of sha256= and 64 hex digits.")),
    )),
    ("m06.observability", (
        (curl("/lab/trace", "X-Request-ID: checkout-42"), trace("checkout-42")),
        (curl("/lab/trace"), trace("req-000001")),
        (curl("/lab/trace?view=summary&token=" + READER, "Authorization: Bearer " + READER),
         trace("req-000002", {"view": "summary", "token": "[redacted]"}, "Bearer [redacted]")),
        (curl("/lab/trace", "X-Request-ID: two words"), trace("req-000003")),
    )),
)


def run(require_curl=None):
    return run_module("M06", LESSONS, FILES, require_curl)


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
