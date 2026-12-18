"""Fixed M05 examples checked against the Inventory Practice API with urllib and curl.

Each lesson runs in order on a freshly started server, as the lessons ask the
learner to do. Lesson Markdown is never executed; only the commands below are.
Every credential here is a published, fictional example for loopback practice.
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

READER = "practice-token-reader"
ADMIN = "practice-token-admin"
API_KEY = "practice-key-0001"
BASIC_VALUE = "bGVhcm5lcjpwcmFjdGljZS1vbmx5"  # base64 of learner:practice-only
CLAIMS = {"aud": "inventory", "exp": 4102444800, "iss": "practice-api", "scope": "read", "sub": "learner"}
# Fixed practice JWTs, signed with the public key in practice-api/inventory_api.py.
JWT_VALID = ("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6"
             "InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ."
             "qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY")
JWT_EXPIRED = ("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjk0NjY4NDgwMCwiaXNzIjoi"
               "cHJhY3RpY2UtYXBpIiwic2NvcGUiOiJyZWFkIiwic3ViIjoibGVhcm5lciJ9."
               "-Yteg6YAYw-N7VdqzIwNcv_twnpIeIvLKRXAcd2801M")
JWT_NONE = ("eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6"
            "InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.")
JWT_TAMPERED = ("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6"
                "InByYWN0aWNlLWFwaSIsInNjb3BlIjoiYWRtaW4iLCJzdWIiOiJsZWFybmVyIn0."
                "qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY")

BOTH = 'Basic realm="practice-api", Bearer realm="practice-api"'
INVALID = 'Bearer realm="practice-api", error="invalid_token"'
SCOPE = 'Bearer realm="practice-api", error="insufficient_scope", scope="admin"'
ORIGIN = "http://localhost:3000"


def response(status, body=None, media=JSON, headers=None):
    return {"status": status, "mediaType": media if (body is not None or media == PROBLEM) else None,
            "body": body, "headers": dict(SERVER, **(headers or {}))}


def problem(status, title, detail, headers=None):
    return response(status, {"type": "about:blank", "title": title, "status": status,
                             "detail": detail}, PROBLEM, headers)


def get(path, *headers, user=None):
    """curl -i with optional -u and -H options, in the order the lessons print them."""
    parts = ["curl -i"] + (["-u " + user] if user else []) + ["-H '" + h + "'" for h in headers]
    return " ".join(parts + [BASE + path])


def bearer(token):
    return "Authorization: Bearer " + token


def who(subject, scheme, scopes):
    return response(200, {"subject": subject, "scheme": scheme, "scopes": scopes})


NO_CREDENTIALS = problem(401, "Unauthorized", "Send credentials to use this resource.", {"WWW-Authenticate": BOTH})
BAD_PASSWORD = problem(401, "Unauthorized", "User name or password is not valid.",
                       {"WWW-Authenticate": 'Basic realm="practice-api"'})
BAD_TOKEN = problem(401, "Unauthorized", "This token is not valid.", {"WWW-Authenticate": INVALID})
NOT_ADMIN = problem(403, "Forbidden", "This credential does not have the admin scope.", {"WWW-Authenticate": SCOPE})
NOT_ADMIN_KEY = problem(403, "Forbidden", "This credential does not have the admin scope.")
READER_OK = who("reader", "Bearer", ["read"])
ADMIN_OK = who("admin", "Bearer", ["read", "admin"])
BASIC_OK = who("learner", "Basic", ["read"])
KEY_OK = who("inventory-script", "ApiKey", ["read"])


def jwt_error(detail):
    return problem(401, "Unauthorized", detail, {"WWW-Authenticate": INVALID})


CORS_BODY = {"message": "CORS practice resource."}
PREFLIGHT = ("curl -i -X OPTIONS -H 'Origin: " + ORIGIN + "' -H 'Access-Control-Request-Method: GET' "
             "-H 'Access-Control-Request-Headers: authorization' " + BASE + "/lab/cors")
PREFLIGHT_DELETE = ("curl -i -X OPTIONS -H 'Origin: " + ORIGIN + "' -H 'Access-Control-Request-Method: DELETE' "
                    + BASE + "/lab/cors")
ALLOW = {"Allow": "GET, HEAD, OPTIONS"}


def limited(remaining):
    return response(200, {"limit": 3, "remaining": remaining},
                    headers={"X-RateLimit-Limit": "3", "X-RateLimit-Remaining": str(remaining)})


TOO_MANY = problem(429, "Too Many Requests", "Too many requests to this resource; wait before retrying.",
                   {"Retry-After": "60", "X-RateLimit-Limit": "3", "X-RateLimit-Remaining": "0"})

LESSONS = (
    ("m05.authn-vs-authz", (
        (get("/lab/whoami"), NO_CREDENTIALS),
        (get("/lab/whoami", bearer(READER)), READER_OK),
        (get("/lab/admin", bearer(READER)), NOT_ADMIN),
        (get("/lab/admin", bearer(ADMIN)), ADMIN_OK),
    )),
    ("m05.basic-and-api-keys", (
        (get("/lab/whoami", user="learner:practice-only"), BASIC_OK),
        (get("/lab/whoami", "Authorization: Basic " + BASIC_VALUE), BASIC_OK),
        (get("/lab/whoami", user="learner:wrong-password"), BAD_PASSWORD),
        (get("/lab/whoami", "X-API-Key: " + API_KEY), KEY_OK),
        (get("/lab/whoami", "X-API-Key: practice-key-9999"),
         problem(401, "Unauthorized", "This API key is not valid.", {"WWW-Authenticate": BOTH})),
        (get("/lab/whoami", "X-API-Key: " + API_KEY, user="learner:practice-only"),
         problem(400, "Bad Request", "Send exactly one credential.")),
    )),
    ("m05.bearer-tokens", (
        (get("/lab/whoami", bearer(READER)), READER_OK),
        (get("/lab/whoami", bearer("practice-token-unknown")), BAD_TOKEN),
        (get("/lab/whoami"), NO_CREDENTIALS),
        (get("/products/1"), response(200, PRODUCTS[1])),
    )),
    ("m05.jwt", (
        (get("/lab/jwt", bearer(JWT_VALID)), response(200, {"claims": CLAIMS})),
        (get("/lab/jwt", bearer(JWT_EXPIRED)), jwt_error("Token has expired.")),
        (get("/lab/jwt", bearer(JWT_NONE)), jwt_error("Token algorithm must be HS256.")),
        (get("/lab/jwt", bearer(JWT_TAMPERED)), jwt_error("Token signature is not valid.")),
    )),
    ("m05.oauth-oidc-overview", (
        (get("/lab/admin", bearer(READER)), NOT_ADMIN),
        (get("/lab/admin", bearer(ADMIN)), ADMIN_OK),
        (get("/lab/jwt", bearer(JWT_VALID)), response(200, {"claims": CLAIMS})),
    )),
    ("m05.https-tls", (
        (get("/health"), response(200, {"status": "ok", "apiVersion": "0.8.0"})),
    )),
    ("m05.cors", (
        (get("/lab/cors", "Origin: " + ORIGIN),
         response(200, CORS_BODY, headers={"Vary": "Origin", "Access-Control-Allow-Origin": ORIGIN})),
        (get("/lab/cors", "Origin: http://localhost:4000"),
         response(200, CORS_BODY, headers={"Vary": "Origin", "Access-Control-Allow-Origin": None})),
        (PREFLIGHT, response(204, headers=dict(ALLOW, **{
            "Vary": "Origin", "Access-Control-Allow-Methods": "GET",
            "Access-Control-Allow-Headers": "Authorization", "Access-Control-Max-Age": "600",
            "Access-Control-Allow-Origin": ORIGIN}))),
        (PREFLIGHT_DELETE, response(204, headers=dict(ALLOW, **{
            "Vary": "Origin", "Access-Control-Allow-Methods": None, "Access-Control-Allow-Origin": None}))),
    )),
    ("m05.api-security-risks", (
        (get("/lab/admin", "X-API-Key: " + API_KEY), NOT_ADMIN_KEY),
        (get("/products/99"), problem(404, "Not Found", "No product has this id.")),
        ("curl -i -X DELETE " + BASE + "/lab/whoami",
         problem(405, "Method Not Allowed", "This resource does not support DELETE.", ALLOW)),
        (get("/lab/whoami", bearer(READER) + "x"), BAD_TOKEN),
    )),
    ("m05.rate-limiting", (
        (get("/lab/limited"), limited(2)),
        (get("/lab/limited"), limited(1)),
        (get("/lab/limited"), limited(0)),
        (get("/lab/limited"), TOO_MANY),
    )),
)


def run(require_curl=None):
    return run_module("M05", LESSONS, FILES, require_curl)


if __name__ == "__main__":
    raise SystemExit(1 if run() else 0)
