"""Fixed M03 examples checked against the Inventory Practice API with urllib and curl.

Each lesson runs in order on a freshly started server, as the lessons ask the
learner to do. Lesson Markdown is never executed; only the commands below are.
"""
import json
from pathlib import Path

from scripts.lesson_smoke import run_module

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "practice-api" / "data" / "inventory.json").read_text(encoding="utf-8"))
PRODUCTS = {p["id"]: p for p in DATA["products"]}
CATEGORIES = [c["id"] for c in DATA["categories"]]
JSON = "application/json"
PROBLEM = "application/problem+json"
SCHEMA_TYPE = "application/schema+json"
SERVER = {"Server": "InventoryPracticeAPI/0.7.0", "Cache-Control": "no-store"}
BASE = "http://127.0.0.1:8080"
ECHO = BASE + "/lab/echo"
NOTES = "Cable test notes\n"
LATIN1 = '{"name":"Cabo de força"}'
FILES = {"notes.txt": NOTES, "latin1.json": {"text": LATIN1, "encoding": "latin-1"}}
NUMBER = {"type": "integer", "minimum": 0, "maximum": 100000000}
SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "Product",
    "type": "object",
    "properties": {
        "sku": {"type": "string", "pattern": "^[A-Z]{3}-[0-9]{3}$"},
        "name": {"type": "string", "minLength": 1, "maxLength": 80, "pattern": "\\S"},
        "category": {"enum": CATEGORIES},
        "priceCents": NUMBER,
        "quantity": NUMBER,
    },
    "required": ["sku", "name", "category", "priceCents", "quantity"],
    "additionalProperties": False,
}


def response(status, body=None, media=JSON, headers=None):
    return {"status": status, "mediaType": media if (body is not None or media == PROBLEM) else None,
            "body": body, "headers": dict(SERVER, **(headers or {}))}


def problem(status, title, detail):
    return response(status, {"type": "about:blank", "title": title, "status": status,
                             "detail": detail}, PROBLEM)


def json_post(document, url=ECHO, method=None):
    """A curl command that sends a JSON document written in single quotes."""
    option = "-X " + method + " " if method else ""
    content_type = "application/merge-patch+json" if method == "PATCH" else JSON
    return "curl -i " + option + "-H 'Content-Type: " + content_type + "' -d '" + document + "' " + url


def echoed(text):
    return response(200, {"mediaType": JSON, "json": json.loads(text), "length": len(text.encode("utf-8"))})


def product(**changes):
    document = {"sku": "TOL-003", "name": "Cable crimper", "category": "tools",
                "priceCents": 2990, "quantity": 25}
    document.update(changes)
    return json.dumps(document, ensure_ascii=False, separators=(",", ":"))


INVALID_JSON = problem(400, "Bad Request", "Request body is not valid JSON.")
TYPES = '{"text":"USB-C","count":2,"price":12.9,"active":true,"tags":["cable","usb"],"note":null}'
TRAILING = '{"sku":"TOL-003",}'
DUPLICATE = '{"quantity":1,"quantity":2}'
BIG = '{"id":12345678901234567890,"ratio":0.1}'
DATE = '{"shippedAt":"2026-12-18T12:00:00Z"}'
UTF8 = '{"name":"Cabo de força"}'
INT_RULE = "Field priceCents must be an integer from 0 to 100000000."
FORM_ECHO = {"mediaType": "application/x-www-form-urlencoded"}
NOT_ACCEPTABLE = problem(406, "Not Acceptable", "This resource is only available as application/json.")
MULTIPART = {"mediaType": "multipart/form-data", "fields": {"sku": ["CAB-010"]},
             "files": [{"field": "upload", "filename": "notes.txt", "contentType": "text/plain",
                        "size": len(NOTES)}]}

TYPES_CMD = json_post(TYPES)
TRAILING_CMD = json_post(TRAILING)
DUPLICATE_CMD = json_post(DUPLICATE)
DECIMAL_CMD = json_post(product(priceCents=29.90), BASE + "/products")
EXPONENT_CMD = json_post(product(priceCents="2.99e3").replace('"2.99e3"', "2.99e3"), BASE + "/products")
BIG_CMD = json_post(BIG)
DATE_CMD = json_post(DATE)
NULL_CMD = json_post('{"quantity":null}', BASE + "/products/1", "PATCH")
EMPTY_PATCH_CMD = json_post("{}", BASE + "/products/1", "PATCH")
UTF8_CMD = json_post(UTF8)
UTF8_FORM_CMD = "curl -i --data-urlencode 'name=Cabo de força' " + ECHO
LATIN1_CMD = "curl -i -H 'Content-Type: application/json' --data-binary @latin1.json " + ECHO
CHARSET_CMD = ("curl -i -H 'Content-Type: application/json; charset=iso-8859-1' --data-binary @latin1.json "
               + ECHO)
FORM_CMD = "curl -i -d 'name=Cable' -d 'qty=2' -d 'qty=3' " + ECHO
MULTIPART_CMD = "curl -i -F 'sku=CAB-010' -F 'upload=@notes.txt;type=text/plain' " + ECHO
FORM_PRODUCT_CMD = "curl -i -d 'sku=TOL-003' " + BASE + "/products"
MISSING_CMD = json_post('{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}',
                        BASE + "/products")
EXTRA_CMD = json_post(product(id=7), BASE + "/products")
STRING_PRICE_CMD = json_post(product(priceCents="2990"), BASE + "/products")
CATEGORY_CMD = json_post(product(category="food"), BASE + "/products")
DUP_SKU_CMD = json_post(product(sku="CBL-001"), BASE + "/products")
VALID_CMD = json_post(product(), BASE + "/products")

LESSONS = (
    ("m03.json-syntax", (
        ("curl -i " + BASE + "/products/1", response(200, PRODUCTS[1])),
        (TYPES_CMD, echoed(TYPES)),
        (TRAILING_CMD, INVALID_JSON),
        (DUPLICATE_CMD, INVALID_JSON),
    )),
    ("m03.json-pitfalls", (
        (DECIMAL_CMD, problem(422, "Unprocessable Content", INT_RULE)),
        (EXPONENT_CMD, response(201, dict(json.loads(product()), id=7), headers={"Location": "/products/7"})),
        (BIG_CMD, echoed(BIG)),
        (DATE_CMD, echoed(DATE)),
        (NULL_CMD, problem(422, "Unprocessable Content", "Field quantity must be an integer from 0 to 100000000.")),
        (EMPTY_PATCH_CMD, response(200, PRODUCTS[1])),
    )),
    ("m03.encoding-utf8", (
        (UTF8_CMD, echoed(UTF8)),
        (UTF8_FORM_CMD, response(200, dict(FORM_ECHO, fields={"name": ["Cabo de força"]}))),
        (LATIN1_CMD, INVALID_JSON),
        (CHARSET_CMD, problem(415, "Unsupported Media Type", "Send text as UTF-8.")),
    )),
    ("m03.content-negotiation", (
        ("curl -i -H 'Accept: application/json' " + BASE + "/products/1", response(200, PRODUCTS[1])),
        ("curl -i -H 'Accept: text/csv' " + BASE + "/products/1", NOT_ACCEPTABLE),
        ("curl -i -H 'Accept: text/html, */*;q=0.1' " + BASE + "/products/1", response(200, PRODUCTS[1])),
        ("curl -i " + BASE + "/schemas/product", response(200, SCHEMA, SCHEMA_TYPE)),
        ("curl -i -H 'Accept: application/json' " + BASE + "/schemas/product",
         problem(406, "Not Acceptable", "This resource is only available as application/schema+json.")),
    )),
    ("m03.forms-and-multipart", (
        (FORM_CMD, response(200, dict(FORM_ECHO, fields={"name": ["Cable"], "qty": ["2", "3"]}))),
        (UTF8_FORM_CMD, response(200, dict(FORM_ECHO, fields={"name": ["Cabo de força"]}))),
        (MULTIPART_CMD, response(200, MULTIPART)),
        (FORM_PRODUCT_CMD, problem(415, "Unsupported Media Type", "Send the body as application/json.")),
    )),
    ("m03.json-schema", (
        ("curl -s " + BASE + "/schemas/product", response(200, SCHEMA, SCHEMA_TYPE)),
        (MISSING_CMD, problem(422, "Unprocessable Content", "Missing field: quantity.")),
        (EXTRA_CMD, problem(422, "Unprocessable Content", "Unknown field: id.")),
    )),
    ("m03.validating-payloads", (
        (FORM_PRODUCT_CMD, problem(415, "Unsupported Media Type", "Send the body as application/json.")),
        (json_post(TRAILING, BASE + "/products"), INVALID_JSON),
        (STRING_PRICE_CMD, problem(422, "Unprocessable Content", INT_RULE)),
        (CATEGORY_CMD, problem(422, "Unprocessable Content",
                               "Field category must be one of " + ", ".join(CATEGORIES) + ".")),
        (DUP_SKU_CMD, problem(409, "Conflict", "A product with this sku already exists.")),
        (VALID_CMD, response(201, dict(json.loads(product()), id=7), headers={"Location": "/products/7"})),
    )),
)


def run(require_curl=None):
    return run_module("M03", LESSONS, FILES, require_curl)


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
