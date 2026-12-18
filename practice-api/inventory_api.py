"""Inventory Practice API: a local, deterministic HTTP API for learners.

Standard library only (Python 3.12+). It listens on 127.0.0.1 only, serves
fictional data from memory and resets every time it starts.

Run:  python practice-api/inventory_api.py --port 8080
Stop: press Ctrl+C in the same terminal.
"""
import argparse
import base64
import hashlib
import hmac
import email.parser
import email.policy
import email.utils
import gzip
import json
import math
import re
import socketserver
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, parse_qsl, unquote_plus, urlencode, urlsplit

API_VERSION = "0.8.0"
HOST = "127.0.0.1"
MAX_BODY = 1048576  # bytes; larger bodies are refused and the connection closed
DATA_FILE = Path(__file__).resolve().parent / "data" / "inventory.json"
OPENAPI_FILE = Path(__file__).resolve().parent / "openapi.json"
PRODUCT_PATH = re.compile(r"/products/([1-9][0-9]{0,8})")
LAB_PATH = re.compile(r"/lab/status/([0-9]{3})")
SKU = re.compile(r"[A-Z]{3}-[0-9]{3}")
FIELDS = ("sku", "name", "category", "priceCents", "quantity")
MAX_NUMBER = 100000000
TITLES = {400: "Bad Request", 401: "Unauthorized", 403: "Forbidden", 404: "Not Found",
          405: "Method Not Allowed", 406: "Not Acceptable", 409: "Conflict", 411: "Length Required",
          413: "Content Too Large", 415: "Unsupported Media Type", 422: "Unprocessable Content",
          429: "Too Many Requests", 500: "Internal Server Error", 502: "Bad Gateway",
          503: "Service Unavailable", 504: "Gateway Timeout"}
# Fixed reason phrases: Python versions differ (3.12 says Unprocessable Entity).
TITLES.update({412: "Precondition Failed", 428: "Precondition Required"})
REASONS = {200: "OK", 201: "Created", 202: "Accepted", 204: "No Content",
           301: "Moved Permanently", 302: "Found", 303: "See Other", 304: "Not Modified",
           307: "Temporary Redirect", 308: "Permanent Redirect", **TITLES}
# Status codes the /lab/status/{code} resource simulates for the M02 lessons.
LAB_CODES = (200, 201, 202, 204, 301, 302, 303, 307, 308, 400, 401, 403, 404, 409, 422,
             429, 500, 502, 503, 504)
ALLOW_LAB = ("GET", "HEAD")
ALLOW_ECHO = ("POST", "OPTIONS")
ECHO_TYPES = ("application/json", "application/x-www-form-urlencoded", "multipart/form-data")
ALLOW_SCHEMA = ("GET", "HEAD", "OPTIONS")
SCHEMA_TYPE = "application/schema+json"
SORT_FIELDS = ("id", "sku", "name", "priceCents", "quantity")
LIST_PARAMS = ("category", "q", "sort", "minPriceCents", "maxPriceCents", "limit", "offset", "cursor")
FILTER_PARAMS = ("category", "q", "sort", "minPriceCents", "maxPriceCents")
DEFAULT_LIMIT, MAX_LIMIT = 20, 100
IDEMPOTENCY_KEY = re.compile(r"[!-~]{1,255}")
ALLOW_HEALTH = ("GET", "HEAD", "OPTIONS")
ALLOW_COLLECTION = ("GET", "HEAD", "POST", "OPTIONS")
ALLOW_ITEM = ("GET", "HEAD", "PUT", "PATCH", "DELETE", "OPTIONS")
WRITE_TYPES = {"POST": ("application/json",), "PUT": ("application/json",),
               "PATCH": ("application/merge-patch+json", "application/json")}

# Security practice resources (M05). Every credential below is a fictional,
# published example for loopback practice: never reuse one anywhere else.
REALM = 'realm="practice-api"'
BASIC_USERS = {"learner": ("practice-only", ("read",))}
API_KEYS = {"practice-key-0001": ("inventory-script", ("read",))}
BEARER_TOKENS = {"practice-token-reader": ("reader", ("read",)),
                 "practice-token-admin": ("admin", ("read", "admin"))}
JWT_KEY = b"practice-only-jwt-key"  # public on purpose: these JWTs prove nothing
JWT_ISSUER, JWT_AUDIENCE = "practice-api", "inventory"
CORS_ORIGIN = "http://localhost:3000"
CORS_METHODS = ("GET",)
CORS_HEADERS = ("authorization",)
CORS_MAX_AGE = "600"
RATE_LIMIT, RATE_BLOCK = 3, 60  # requests allowed, then seconds blocked
ALLOW_SECURE = ("GET", "HEAD", "OPTIONS")
SECURE_PATHS = ("/lab/whoami", "/lab/admin", "/lab/jwt", "/lab/cors", "/lab/limited")
# Caching and reliability practice resources (M06).
READ_ONLY = ("GET", "HEAD", "OPTIONS")
RELIABILITY = {"/lab/cache/catalog": READ_ONLY, "/lab/cache/profile": READ_ONLY,
               "/lab/settings": ("GET", "HEAD", "PUT", "OPTIONS"), "/lab/report": READ_ONLY,
               "/lab/slow": READ_ONLY, "/lab/flaky": READ_ONLY, "/lab/webhooks": ("POST", "OPTIONS"),
               "/lab/trace": READ_ONLY}
CACHED = {"/lab/cache/catalog": ("public, max-age=300", '"catalog-v1"'),
          "/lab/cache/profile": ("private, no-cache", '"profile-v1"')}
LAST_MODIFIED = "Tue, 01 Dec 2026 09:00:00 GMT"
ENTITY_TAG = re.compile(r'(W/)?("[\x21\x23-\x7e]*")')
MAX_DELAY_MS = 3000
FLAKY_FAILURES = 2
WEBHOOK_SECRET = b"practice-webhook-secret"  # public on purpose, like JWT_KEY
WEBHOOK_ID = re.compile(r"[A-Za-z0-9_-]{1,64}")
WEBHOOK_TIMESTAMP = re.compile(r"[0-9]{1,12}")
WEBHOOK_SIGNATURE = re.compile(r"sha256=[0-9a-f]{64}")
REQUEST_ID = re.compile(r"[A-Za-z0-9._:-]{1,64}")
SENSITIVE_PARAMS = ("token", "access_token", "apikey", "api_key", "password", "secret")


class ApiError(Exception):
    def __init__(self, status, detail, headers=()):
        super().__init__(detail)
        self.status = status
        self.detail = detail
        self.headers = list(headers)


def b64url(raw):
    return base64.urlsafe_b64encode(raw).decode("ascii").rstrip("=")


def b64url_decode(text):
    if not re.fullmatch(r"[A-Za-z0-9_-]*", text) or len(text) % 4 == 1:
        raise ValueError("not base64url")
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def sign_jwt(claims, header=None, key=JWT_KEY):
    """Build a compact JWS; used to publish the fixed practice tokens."""
    header = {"alg": "HS256", "typ": "JWT"} if header is None else header
    signing_input = b64url(encode(header)) + "." + b64url(encode(claims))
    signature = hmac.new(key, signing_input.encode("ascii"), hashlib.sha256).digest()
    return signing_input + "." + b64url(signature)


def verify_jwt(token, now):
    """Return the claims of a valid practice JWT or raise ApiError(401)."""
    def invalid(detail):
        return ApiError(401, detail, [("WWW-Authenticate", "Bearer " + REALM + ', error="invalid_token"')])
    parts = token.split(".")
    if len(parts) != 3:
        raise invalid("Token is not a JWT with three parts.")
    try:
        header = json.loads(b64url_decode(parts[0]).decode("utf-8"), object_pairs_hook=unique_object)
        claims = json.loads(b64url_decode(parts[1]).decode("utf-8"), object_pairs_hook=unique_object)
        signature = b64url_decode(parts[2])
    except (ValueError, UnicodeError, RecursionError):
        raise invalid("Token parts are not base64url-encoded JSON.") from None
    if not (isinstance(header, dict) and isinstance(claims, dict)):
        raise invalid("Token parts are not base64url-encoded JSON.")
    # The server, not the token, decides the algorithm: alg "none" is refused.
    if header.get("alg") != "HS256":
        raise invalid("Token algorithm must be HS256.")
    expected = hmac.new(JWT_KEY, (parts[0] + "." + parts[1]).encode("ascii"), hashlib.sha256).digest()
    if not hmac.compare_digest(signature, expected):
        raise invalid("Token signature is not valid.")
    if claims.get("iss") != JWT_ISSUER or claims.get("aud") != JWT_AUDIENCE:
        raise invalid("Token was not issued by practice-api for inventory.")
    exp = claims.get("exp")
    if type(exp) is not int or exp <= now:
        raise invalid("Token has expired.")
    return claims


def entity_tags(header):
    """Parse an If-Match or If-None-Match value: "*", a list of (weak, tag), or None if malformed."""
    if header.strip() == "*":
        return "*"
    tags = []
    for item in header.split(","):
        match = ENTITY_TAG.fullmatch(item.strip())
        if not match:
            return None
        tags.append((bool(match.group(1)), match.group(2)))
    return tags


def none_match(header, etag):
    """If-None-Match uses weak comparison: W/"a" matches "a"."""
    tags = entity_tags(header)
    return tags == "*" or bool(tags) and any(tag == etag for _, tag in tags)


def if_match(header, etag):
    """If-Match uses strong comparison: a weak tag never matches."""
    tags = entity_tags(header)
    return tags == "*" or bool(tags) and any(not weak and tag == etag for weak, tag in tags)


def not_modified_since(header, last_modified):
    try:
        since = email.utils.parsedate_to_datetime(header)
    except (TypeError, ValueError, IndexError):
        return False  # an invalid date is ignored, as RFC 9110 requires
    if since is None or since.tzinfo is None:
        return False
    return since >= email.utils.parsedate_to_datetime(last_modified)


def gzip_accepted(header):
    """True if Accept-Encoding allows gzip (q > 0), directly or through *."""
    weights = {}
    for item in (header or "").split(","):
        token, *params = item.split(";")
        token = token.strip().lower()
        if not token:
            continue
        weight = 1.0
        for param in params:
            name, _, value = param.partition("=")
            if name.strip().lower() == "q":
                value = value.strip()
                weight = float(value) if re.fullmatch(r"0(\.[0-9]{0,3})?|1(\.0{0,3})?", value) else 0.0
        weights[token] = weight
    for name in ("gzip", "x-gzip"):
        if name in weights:
            return weights[name] > 0
    return weights.get("*", 0) > 0


def webhook_signature(webhook_id, timestamp, body, key=WEBHOOK_SECRET):
    message = webhook_id.encode("ascii") + b"." + timestamp.encode("ascii") + b"." + body
    return "sha256=" + hmac.new(key, message, hashlib.sha256).hexdigest()


def redact_target(target):
    """Replace the values of sensitive query parameters, keeping everything else as sent."""
    path, sep, query = target.partition("?")
    if not sep:
        return target
    items = []
    for item in query.split("&"):
        name = item.partition("=")[0]
        items.append(name + "=[redacted]" if unquote_plus(name).lower() in SENSITIVE_PARAMS else item)
    return path + "?" + "&".join(items)


def load_data(path=DATA_FILE):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def encode(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")


def problem(status, detail):
    return {"type": "about:blank", "title": TITLES[status], "status": status, "detail": detail}


def unique_object(pairs):
    keys = [key for key, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)


def reject_constant(name):
    raise ValueError("non-standard constant " + name)


class JsonNumber(float):
    """A JSON number with a fraction or exponent; whole is True only if its
    exact decimal value has no fractional part (2.99e3, 2990.0)."""
    whole = False


def finite_float(text):
    value = JsonNumber(text)
    if not math.isfinite(value):
        # 1e400 is valid JSON syntax but overflows; echoing it would send Infinity.
        raise ValueError("number out of range")
    # Decide on the exact decimal text, not the rounded float: 1e-400 and
    # 0.99999999999999999 round to whole floats but are not whole numbers.
    value.whole = whole_number_text(text)
    return value


def whole_number_text(text):
    """True if a JSON number's exact value has no fractional part."""
    mantissa, _, exponent = text.lower().partition("e")
    integer, _, fraction = mantissa.lstrip("-").partition(".")
    digits = (integer + fraction).rstrip("0")
    if not digits.strip("0"):
        return True  # zero, however it is written
    # The value is digits * 10 ** scale; it is whole when scale >= 0. Comparing
    # lengths avoids converting an exponent of any size into an integer.
    scale_sign = -1 if exponent.startswith("-") else 1
    exponent = exponent.lstrip("+-").lstrip("0") or "0"
    shift = len(fraction) - (len(integer + fraction) - len(digits))  # places left of the point
    if scale_sign < 0:
        return shift <= 0 and (len(exponent) < 20 and int(exponent) <= -shift)
    return len(exponent) >= 20 or int(exponent) >= shift


def parse_json_body(raw):
    try:
        document = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object,
                              parse_constant=reject_constant, parse_float=finite_float)
        # Escaped lone surrogates such as "\ud800" decode but are not valid
        # Unicode text; reject them before they can reach shared state.
        encode(document)
        return document
    except (UnicodeError, ValueError, RecursionError):
        raise ApiError(400, "Request body is not valid JSON.") from None


def media_params(header):
    """Split a Content-Type or media range into (type, {parameter: value})."""
    parts = header.split(";")
    params = {}
    for part in parts[1:]:
        name, _, value = part.partition("=")
        params[name.strip().lower()] = value.strip().strip('"')
    return parts[0].strip().lower(), params


def accepts(header, offered):
    """True if an Accept header allows the offered media type (RFC 9110 12.5.1).
    The most specific matching range decides; q=0 excludes."""
    if header is None or not header.strip():
        return True
    kind, subtype = offered.split("/")
    best = None
    for item in header.split(","):
        if not item.strip():
            continue
        media, *parts = [part.strip() for part in item.split(";")]
        media, quality, extra = media.lower(), "1", {}
        for part in parts:
            name, _, value = part.partition("=")
            name = name.strip().lower()
            if name == "q":
                quality = value.strip()
                break  # parameters after q are accept extensions
            extra[name] = value.strip().strip('"').lower()
        try:
            quality = float(quality)
        except ValueError:
            continue
        if not 0 <= quality <= 1:
            continue
        # A range with media parameters matches only a representation that has
        # them; this API serves UTF-8 without other parameters.
        if any(not (name == "charset" and value == "utf-8") for name, value in extra.items()):
            continue
        rank = (3 if media == offered else 2 if media == kind + "/*" else 1 if media == "*/*" else 0)
        # A range with matching parameters is more specific than the same range without.
        rank = rank * 2 + bool(extra) if rank else 0
        if rank and (best is None or rank > best[0]):
            best = (rank, quality)
    return best is not None and best[1] > 0


def product_schema(categories):
    """JSON Schema (draft 2020-12) for the product documents clients send."""
    number = {"type": "integer", "minimum": 0, "maximum": MAX_NUMBER}
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "Product",
        "type": "object",
        "properties": {
            "sku": {"type": "string", "pattern": "^[A-Z]{3}-[0-9]{3}$"},
            "name": {"type": "string", "minLength": 1, "maxLength": 80, "pattern": "\\S"},
            "category": {"enum": categories},
            "priceCents": number,
            "quantity": number,
        },
        "required": list(FIELDS),
        "additionalProperties": False,
    }


def integer_param(params, name, low, high):
    value = params[name][0]
    digits = value.lstrip("0") or "0"
    # Length is checked before int(), which rejects very long digit strings.
    if not (value.isascii() and value.isdigit() and len(digits) <= len(str(high))
            and low <= int(digits) <= high):
        raise ApiError(400, "Parameter %s must be an integer from %d to %d." % (name, low, high))
    return int(digits)


def encode_cursor(fingerprint, key):
    raw = json.dumps({"f": fingerprint, "k": key}, separators=(",", ":"), sort_keys=True)
    return base64.urlsafe_b64encode(raw.encode("utf-8")).decode("ascii").rstrip("=")


def decode_cursor(token, fingerprint, kind):
    """Return the (sort value, id) a cursor points after, or raise 400."""
    try:
        padded = token + "=" * (-len(token) % 4)
        data = json.loads(base64.urlsafe_b64decode(padded.encode("ascii")).decode("utf-8"))
        key = data["k"]
        if data["f"] != fingerprint or not (isinstance(key, list) and len(key) == 2
                                            and type(key[0]) is kind and type(key[1]) is int):
            raise ValueError("cursor for another query")
        return key
    except (ValueError, KeyError, TypeError, UnicodeError, AttributeError, RecursionError):
        raise ApiError(400, "Parameter cursor is not valid for this query.") from None


def parse_form(raw):
    try:
        text = raw.decode("ascii")
        return parse_qs(text, keep_blank_values=True, strict_parsing=bool(text), errors="strict")
    except (UnicodeError, ValueError):
        raise ApiError(400, "Request body is not valid application/x-www-form-urlencoded.") from None


def parse_multipart(content_type, raw):
    """Return (fields, files) from a multipart/form-data body."""
    invalid = ApiError(400, "Request body is not valid multipart/form-data.")
    if not media_params(content_type)[1].get("boundary"):
        raise invalid
    message = email.parser.BytesParser(policy=email.policy.HTTP).parsebytes(
        b"Content-Type: " + content_type.encode("latin-1") + b"\r\n\r\n" + raw)
    if not message.is_multipart() or message.defects:
        raise invalid
    fields, files = {}, []
    try:
        for part in message.iter_parts():
            name = part.get_param("name", header="content-disposition")
            if part.get_content_disposition() != "form-data" or not name or part.defects:
                raise invalid
            # Header bytes arrive as surrogate escapes; names are UTF-8 (RFC 7578).
            name = utf8(name)
            payload = part.get_payload(decode=True) or b""
            filename = part.get_filename()
            if filename is None:
                fields.setdefault(name, []).append(payload.decode("utf-8"))
            else:
                files.append({"field": name, "filename": utf8(filename),
                              "contentType": part.get_content_type(), "size": len(payload)})
    except UnicodeError:
        raise invalid from None
    return fields, files


def utf8(value):
    if not isinstance(value, str):
        raise UnicodeError("not text")
    return value.encode("utf-8", "surrogateescape").decode("utf-8")


def validate(document, categories, partial):
    """Return the first validation error for a product document, or None.
    Whole-number floats in priceCents and quantity are converted to int in place."""
    if not isinstance(document, dict):
        return "Request body must be a JSON object."
    unknown = sorted(set(document) - set(FIELDS))
    if unknown:
        return "Unknown field: " + unknown[0] + "."
    if not partial:
        missing = [field for field in FIELDS if field not in document]
        if missing:
            return "Missing field: " + missing[0] + "."
    for field in FIELDS:
        if field not in document:
            continue
        value = document[field]
        if field == "sku" and not (isinstance(value, str) and SKU.fullmatch(value)):
            return "Field sku must be three capital letters, a hyphen and three digits."
        if field == "name" and not (isinstance(value, str) and value.strip() and len(value) <= 80):
            return "Field name must be a non-empty string of at most 80 characters."
        if field == "category" and value not in categories:
            return "Field category must be one of " + ", ".join(categories) + "."
        if field in ("priceCents", "quantity"):
            # Like JSON Schema, a number with no fractional part is an integer:
            # 2.99e3 and 2990.0 mean 2990 and are stored as 2990.
            if type(value) is JsonNumber and value.whole:
                value = document[field] = int(value)
            if not (type(value) is int and 0 <= value <= MAX_NUMBER):
                return "Field " + field + " must be an integer from 0 to " + str(MAX_NUMBER) + "."
    return None


class InventoryHandler(BaseHTTPRequestHandler):
    server_version = "InventoryPracticeAPI/" + API_VERSION
    sys_version = ""
    protocol_version = "HTTP/1.1"

    def version_string(self):
        return self.server_version

    def send(self, status, payload=None, media_type="application/json", headers=(), cache="no-store",
             compress=False):
        body = b"" if payload is None else encode(payload)
        self.send_response(status, REASONS[status])
        if payload is not None:
            self.send_header("Content-Type", media_type)
            if compress:
                # Compressed on the fly: sent in chunks, so the size is not announced.
                body = gzip.compress(body, mtime=0)
                self.send_header("Content-Encoding", "gzip")
                self.send_header("Transfer-Encoding", "chunked")
            else:
                self.send_header("Content-Length", str(len(body)))
        elif status not in (204, 304):
            self.send_header("Content-Length", "0")
        self.send_header("Cache-Control", cache)
        for name, value in headers:
            self.send_header(name, value)
        if self.close_connection:
            self.send_header("Connection", "close")
        self.end_headers()
        if self.command != "HEAD" and body:
            if compress:
                body = b"%x\r\n%s\r\n0\r\n\r\n" % (len(body), body)
            self.wfile.write(body)

    def fail(self, status, detail, allow=None, headers=()):
        headers = ([("Allow", ", ".join(allow))] if allow else []) + list(headers)
        self.send(status, problem(status, detail), "application/problem+json", headers)

    def read_body(self):
        """Read the framed body. Return (bytes, None) or (None, ApiError).
        On error the connection is closed so leftover bytes are never parsed
        as the next request."""
        if self.headers.get("Transfer-Encoding") is not None:
            self.close_connection = True
            return None, ApiError(411, "Send the body with a single Content-Length header.")
        lengths = self.headers.get_all("Content-Length") or []
        if not lengths:
            return b"", None
        if len(lengths) != 1 or not (lengths[0].isascii() and lengths[0].isdigit()):
            self.close_connection = True
            return None, ApiError(400, "Content-Length must be one non-negative integer.")
        remaining = int(lengths[0])
        if remaining > MAX_BODY:
            self.close_connection = True
            return None, ApiError(413, "Request body is larger than %d bytes." % MAX_BODY)
        chunks = []
        while remaining:
            chunk = self.rfile.read(min(remaining, 65536))
            if not chunk:
                self.close_connection = True
                return None, ApiError(400, "Request body is shorter than its Content-Length.")
            chunks.append(chunk)
            remaining -= len(chunk)
        return b"".join(chunks), None

    def media_type(self):
        return self.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()

    def require_utf8(self):
        charset = media_params(self.headers.get("Content-Type", ""))[1].get("charset")
        if charset is not None and charset.lower() != "utf-8":
            raise ApiError(415, "Send text as UTF-8.")

    def find(self, product_id):
        for product in self.server.data["products"]:
            if product["id"] == product_id:
                return product
        return None

    def list_products(self, query):
        params = parse_qs(query, keep_blank_values=True)
        for name in LIST_PARAMS:
            if len(params.get(name, [])) > 1:
                raise ApiError(400, "Parameter " + name + " must appear at most once.")
        items = self.server.data["products"]
        if "category" in params:
            items = [p for p in items if p["category"] == params["category"][0]]
        if "q" in params:
            needle = params["q"][0].casefold()
            items = [p for p in items if needle in p["name"].casefold()]
        for name, keep in (("minPriceCents", lambda p, v: p["priceCents"] >= v),
                           ("maxPriceCents", lambda p, v: p["priceCents"] <= v)):
            if name in params:
                bound = integer_param(params, name, 0, MAX_NUMBER)
                items = [p for p in items if keep(p, bound)]
        sort = params.get("sort", ["id"])[0]
        field, descending = sort.lstrip("-"), sort.startswith("-")
        if field not in SORT_FIELDS or sort.count("-") > 1:
            raise ApiError(400, "Parameter sort must be one of " + ", ".join(SORT_FIELDS)
                           + ", optionally prefixed with - for descending order.")
        # Ties are broken by id, so every order is total and cursors are stable.
        items = sorted(items, key=lambda p: (p[field], p["id"]), reverse=descending)
        if not any(name in params for name in ("limit", "offset", "cursor")):
            return {"items": items, "count": len(items)}, []
        if "offset" in params and "cursor" in params:
            raise ApiError(400, "Use either offset or cursor, not both.")
        limit = integer_param(params, "limit", 1, MAX_LIMIT) if "limit" in params else DEFAULT_LIMIT
        kept = [(name, params[name][0]) for name in FILTER_PARAMS if name in params]
        fingerprint = urlencode(kept)
        total = len(items)
        if "cursor" in params:
            kind = str if field in ("sku", "name") else int
            after = decode_cursor(params["cursor"][0], fingerprint, kind)
            beyond = (lambda p: [p[field], p["id"]] < after) if descending else (
                lambda p: [p[field], p["id"]] > after)
            start = next((i for i, p in enumerate(items) if beyond(p)), len(items))
        else:
            start = integer_param(params, "offset", 0, MAX_NUMBER) if "offset" in params else 0
        page = items[start:start + limit]
        result = {"items": page, "count": len(page), "total": total, "limit": limit}
        # offset in the query selects offset pagination; otherwise next links carry a cursor.
        following = None
        if start + len(page) < len(items):
            if "offset" in params:
                following = kept + [("limit", str(limit)), ("offset", str(start + limit))]
            else:
                token = encode_cursor(fingerprint, [page[-1][field], page[-1]["id"]])
                following = kept + [("limit", str(limit)), ("cursor", token)]
        if "offset" in params:
            result["offset"] = start
        result["next"] = None if following is None else "/products?" + urlencode(following)
        headers = [] if following is None else [("Link", "<%s>; rel=\"next\"" % result["next"])]
        return result, headers

    def handle_method(self):
        body, body_error = self.read_body()
        target = urlsplit(self.path)
        method = self.command
        match = PRODUCT_PATH.fullmatch(target.path)
        lab = LAB_PATH.fullmatch(target.path)
        if lab:
            return self.lab(int(lab.group(1)), body_error)
        if target.path == "/lab/echo":
            return self.echo(body, body_error)
        if target.path in SECURE_PATHS:
            return self.secure(target.path, body_error)
        if target.path in RELIABILITY:
            return self.reliability(target, body, body_error)
        if target.path == "/schemas/product":
            return self.schema(body_error)
        if target.path == "/openapi.json":
            return self.openapi(body_error)
        if target.path == "/health":
            allow = ALLOW_HEALTH
        elif target.path == "/products":
            allow = ALLOW_COLLECTION
        elif match:
            allow = ALLOW_ITEM
        else:
            return self.fail(404, "No resource matches this path.")
        if method not in allow:
            return self.fail(405, "This resource does not support " + method + ".", allow)
        try:
            document = None
            if body_error:
                # Never act on a request whose body framing is broken.
                raise body_error
            if method in ("GET", "HEAD") and not accepts(self.headers.get("Accept"), "application/json"):
                raise ApiError(406, "This resource is only available as application/json.")
            if method in WRITE_TYPES:
                if self.media_type() not in WRITE_TYPES[method]:
                    raise ApiError(415, "Send the body as " + " or ".join(WRITE_TYPES[method]) + ".")
                self.require_utf8()
                document = parse_json_body(body)
                self.body_digest = hashlib.sha256(body).hexdigest()
            with self.server.lock:
                status, payload, headers = self.dispatch(target, match, method, document)
                # Encode inside the lock: the payload may be shared state.
                payload = None if payload is None else json.loads(encode(payload))
        except ApiError as error:
            return self.fail(error.status, error.detail)
        if method == "OPTIONS":
            headers = [("Allow", ", ".join(allow))]
        self.send(status, payload, headers=headers)

    def lab(self, code, body_error):
        """Simulate a status code: a teaching aid, not a resource."""
        if self.command not in ALLOW_LAB:
            return self.fail(405, "This resource does not support " + self.command + ".", ALLOW_LAB)
        if body_error:
            return self.fail(body_error.status, body_error.detail)
        if code not in LAB_CODES:
            return self.fail(404, "The lab does not simulate this status code.")
        headers = []
        if code in (201, 301, 302, 303, 307, 308):
            headers.append(("Location", "/products/1" if code == 201 else "/products"))
        if code == 401:
            headers.append(("WWW-Authenticate", 'Bearer realm="practice-api"'))
        if code in (429, 503):
            headers.append(("Retry-After", "30"))
        if code >= 400:
            self.send(code, problem(code, "The lab simulated this status code."),
                      "application/problem+json", headers)
        elif code in (200, 201, 202):
            self.send(code, {"code": code, "reason": REASONS[code]}, headers=headers)
        else:
            self.send(code, None, headers=headers)

    def echo(self, body, body_error):
        """Report how the server parsed a request body: a teaching aid."""
        if self.command not in ALLOW_ECHO:
            return self.fail(405, "This resource does not support " + self.command + ".", ALLOW_ECHO)
        if body_error:
            return self.fail(body_error.status, body_error.detail)
        if self.command == "OPTIONS":
            return self.send(204, None, headers=[("Allow", ", ".join(ALLOW_ECHO))])
        media = self.media_type()
        try:
            if media not in ECHO_TYPES:
                raise ApiError(415, "Send the body as " + ", ".join(ECHO_TYPES) + ".")
            report = {"mediaType": media}
            if media == "application/json":
                self.require_utf8()
                report["json"] = parse_json_body(body)
                report["length"] = len(body)
            elif media == "application/x-www-form-urlencoded":
                self.require_utf8()
                # No length here or for multipart: clients encode spaces and
                # choose boundaries differently, so the size is not fixed.
                report["fields"] = parse_form(body)
            else:
                report["fields"], report["files"] = parse_multipart(self.headers["Content-Type"], body)
        except ApiError as error:
            return self.fail(error.status, error.detail)
        self.send(200, report)

    def authenticate(self):
        """Return (subject, scheme, scopes) for one valid credential, or raise 401/400."""
        authorization = self.headers.get_all("Authorization") or []
        api_key = self.headers.get_all("X-API-Key") or []
        challenge = [("WWW-Authenticate", "Basic " + REALM + ", Bearer " + REALM)]
        if len(authorization) + len(api_key) > 1:
            raise ApiError(400, "Send exactly one credential.")
        if api_key:
            if api_key[0] not in API_KEYS:
                raise ApiError(401, "This API key is not valid.", challenge)
            subject, scopes = API_KEYS[api_key[0]]
            return subject, "ApiKey", scopes
        if not authorization:
            raise ApiError(401, "Send credentials to use this resource.", challenge)
        scheme, _, value = authorization[0].strip().partition(" ")
        value = value.strip()
        if scheme.lower() == "basic":
            try:
                user, sep, password = b64url_decode(value.replace("+", "-").replace("/", "_").rstrip("=")
                                                    ).decode("utf-8").partition(":")
            except (ValueError, UnicodeError):
                sep = ""
            known = BASIC_USERS.get(user) if sep else None
            # Compare in constant time so the response time does not hint at the password.
            if known is None or not hmac.compare_digest(password.encode("utf-8"), known[0].encode("utf-8")):
                raise ApiError(401, "User name or password is not valid.", [("WWW-Authenticate", "Basic " + REALM)])
            return user, "Basic", known[1]
        if scheme.lower() == "bearer":
            if value not in BEARER_TOKENS:
                raise ApiError(401, "This token is not valid.",
                               [("WWW-Authenticate", "Bearer " + REALM + ', error="invalid_token"')])
            subject, scopes = BEARER_TOKENS[value]
            return subject, "Bearer", scopes
        raise ApiError(401, "Use the Basic or Bearer scheme, or an X-API-Key header.", challenge)

    def cors_headers(self, preflight):
        """CORS answers for the one allowed origin; other origins get no CORS headers."""
        origin = self.headers.get("Origin")
        headers = [("Vary", "Origin")]
        if origin != CORS_ORIGIN:
            return headers
        if preflight:
            method = self.headers.get("Access-Control-Request-Method", "")
            asked = [h.strip().lower() for h in self.headers.get("Access-Control-Request-Headers", "").split(",")
                     if h.strip()]
            if method not in CORS_METHODS or any(h not in CORS_HEADERS for h in asked):
                return headers
            headers += [("Access-Control-Allow-Methods", ", ".join(CORS_METHODS)),
                        ("Access-Control-Allow-Headers", "Authorization"),
                        ("Access-Control-Max-Age", CORS_MAX_AGE)]
        return headers + [("Access-Control-Allow-Origin", CORS_ORIGIN)]

    def rate_limit(self):
        """Allow RATE_LIMIT requests, then block for RATE_BLOCK seconds from the first refusal."""
        server = self.server
        now = server.clock()
        with server.lock:
            if server.blocked_until is not None and now >= server.blocked_until:
                server.blocked_until, server.used = None, 0
            if server.blocked_until is None and server.used < RATE_LIMIT:
                server.used += 1
                remaining = RATE_LIMIT - server.used
                return [("X-RateLimit-Limit", str(RATE_LIMIT)), ("X-RateLimit-Remaining", str(remaining))], remaining
            if server.blocked_until is None:
                server.blocked_until = now + RATE_BLOCK
                wait = RATE_BLOCK
            else:
                # Clamp: float rounding in blocked_until - now must never exceed the block.
                wait = min(RATE_BLOCK, max(1, math.ceil(server.blocked_until - now)))
        raise ApiError(429, "Too many requests to this resource; wait before retrying.",
                       [("Retry-After", str(wait)), ("X-RateLimit-Limit", str(RATE_LIMIT)),
                        ("X-RateLimit-Remaining", "0")])

    def secure(self, path, body_error):
        """Authentication, authorization, CORS and rate-limit practice resources."""
        method = self.command
        if method not in ALLOW_SECURE:
            return self.fail(405, "This resource does not support " + method + ".", ALLOW_SECURE)
        if body_error:
            return self.fail(body_error.status, body_error.detail)
        if method == "OPTIONS":
            cors = self.cors_headers(preflight=True) if path == "/lab/cors" else []
            return self.send(204, None, headers=[("Allow", ", ".join(ALLOW_SECURE))] + cors)
        try:
            if not accepts(self.headers.get("Accept"), "application/json"):
                raise ApiError(406, "This resource is only available as application/json.")
            headers = []
            if path == "/lab/cors":
                headers = self.cors_headers(preflight=False)
                payload = {"message": "CORS practice resource."}
            elif path == "/lab/limited":
                headers, remaining = self.rate_limit()
                payload = {"limit": RATE_LIMIT, "remaining": remaining}
            elif path == "/lab/jwt":
                scheme, _, token = (self.headers.get("Authorization") or "").strip().partition(" ")
                if scheme.lower() != "bearer" or not token.strip():
                    raise ApiError(401, "Send a JWT as a Bearer token.",
                                   [("WWW-Authenticate", "Bearer " + REALM)])
                payload = {"claims": verify_jwt(token.strip(), int(time.time()))}
            else:
                subject, scheme, scopes = self.authenticate()
                if path == "/lab/admin" and "admin" not in scopes:
                    extra = ([("WWW-Authenticate", "Bearer " + REALM + ', error="insufficient_scope", scope="admin"')]
                             if scheme == "Bearer" else [])
                    raise ApiError(403, "This credential does not have the admin scope.", extra)
                payload = {"subject": subject, "scheme": scheme, "scopes": list(scopes)}
        except ApiError as error:
            return self.fail(error.status, error.detail, headers=error.headers)
        self.send(200, payload, headers=headers)

    def reliability(self, target, body, body_error):
        """Caching, conditional request, compression, timeout, retry, webhook and tracing practice."""
        path, method, allow = target.path, self.command, RELIABILITY[target.path]
        if method not in allow:
            return self.fail(405, "This resource does not support " + method + ".", allow)
        if body_error:
            return self.fail(body_error.status, body_error.detail)
        if method == "OPTIONS":
            return self.send(204, None, headers=[("Allow", ", ".join(allow))])
        try:
            if method in ("GET", "HEAD") and not accepts(self.headers.get("Accept"), "application/json"):
                raise ApiError(406, "This resource is only available as application/json.")
            if path in CACHED:
                return self.cached(path)
            if path == "/lab/settings":
                return self.settings(method, body)
            if path == "/lab/webhooks":
                return self.webhook(body)
            if path == "/lab/report":
                products = [{"id": p["id"], "sku": p["sku"], "name": p["name"], "quantity": p["quantity"]}
                            for p in self.server.data["products"]]
                return self.send(200, {"report": "stock", "products": products},
                                 headers=[("Vary", "Accept-Encoding")],
                                 compress=gzip_accepted(self.headers.get("Accept-Encoding")))
            if path == "/lab/slow":
                params = parse_qs(target.query, keep_blank_values=True)
                if set(params) - {"delayMs"} or len(params.get("delayMs", ["0"])) != 1:
                    raise ApiError(400, "Use only the delayMs parameter, at most once.")
                delay = integer_param(params, "delayMs", 0, MAX_DELAY_MS) if params else 0
                time.sleep(delay / 1000)
                return self.send(200, {"delayMs": delay})
            if path == "/lab/flaky":
                with self.server.lock:
                    self.server.flaky_calls += 1
                    attempt = self.server.flaky_calls
                if attempt <= FLAKY_FAILURES:
                    raise ApiError(503, "The practice service is temporarily unavailable; retry later.",
                                   [("Retry-After", "1")])
                return self.send(200, {"attempt": attempt, "message": "Recovered after %d failed attempts."
                                       % FLAKY_FAILURES})
            return self.trace(target)
        except ApiError as error:
            return self.fail(error.status, error.detail, headers=error.headers)

    def cached(self, path):
        cache, etag = CACHED[path]
        headers = [("ETag", etag)]
        if path == "/lab/cache/catalog":
            headers.append(("Last-Modified", LAST_MODIFIED))
            payload = {"catalog": "winter-2026", "categories": [c["id"] for c in self.server.data["categories"]]}
        else:
            payload = {"user": "learner", "theme": "dark", "language": "en"}
        match = self.headers.get("If-None-Match")
        if match is not None:
            fresh = none_match(match, etag)
        else:
            since = self.headers.get("If-Modified-Since")
            fresh = since is not None and path == "/lab/cache/catalog" and not_modified_since(since, LAST_MODIFIED)
        if fresh:
            return self.send(304, None, headers=headers, cache=cache)
        return self.send(200, payload, headers=headers, cache=cache)

    def settings(self, method, body):
        if method in ("GET", "HEAD"):
            with self.server.lock:
                current, etag = dict(self.server.settings), '"settings-v%d"' % self.server.settings_version
            match = self.headers.get("If-None-Match")
            if match is not None and none_match(match, etag):
                return self.send(304, None, headers=[("ETag", etag)], cache="no-cache")
            return self.send(200, current, headers=[("ETag", etag)], cache="no-cache")
        if self.media_type() != "application/json":
            raise ApiError(415, "Send the body as application/json.")
        self.require_utf8()
        document = parse_json_body(body)
        match = self.headers.get("If-Match")
        if match is None:
            raise ApiError(428, "Send If-Match with the ETag from your last GET.")
        value = document.get("lowStockThreshold") if isinstance(document, dict) else None
        if isinstance(value, JsonNumber) and value.whole:
            value = int(value)
        valid = (isinstance(document, dict) and set(document) == {"lowStockThreshold"}
                 and type(value) is int and 0 <= value <= 1000)
        with self.server.lock:
            # Compare and update under one lock: two writers with the same ETag cannot both win.
            etag = '"settings-v%d"' % self.server.settings_version
            if not if_match(match, etag):
                raise ApiError(412, "The settings changed since that ETag; GET them again.", [("ETag", etag)])
            if not valid:
                raise ApiError(422, "Send exactly {\"lowStockThreshold\": an integer from 0 to 1000}.")
            self.server.settings = {"lowStockThreshold": value}
            self.server.settings_version += 1
            current, etag = dict(self.server.settings), '"settings-v%d"' % self.server.settings_version
        return self.send(200, current, headers=[("ETag", etag)], cache="no-cache")

    def webhook(self, body):
        if self.media_type() != "application/json":
            raise ApiError(415, "Send the body as application/json.")
        self.require_utf8()
        webhook_id = self.headers.get("Webhook-Id") or ""
        timestamp = self.headers.get("Webhook-Timestamp") or ""
        signature = self.headers.get("Webhook-Signature") or ""
        if not (WEBHOOK_ID.fullmatch(webhook_id) and WEBHOOK_TIMESTAMP.fullmatch(timestamp)
                and WEBHOOK_SIGNATURE.fullmatch(signature)):
            raise ApiError(400, "Send Webhook-Id, Webhook-Timestamp and a Webhook-Signature of sha256= and 64 hex digits.")
        # Sign the exact bytes received, before parsing; a real receiver also rejects old timestamps.
        if not hmac.compare_digest(signature, webhook_signature(webhook_id, timestamp, body)):
            raise ApiError(403, "Webhook signature does not match.")
        document = parse_json_body(body)
        if not isinstance(document, dict) or not isinstance(document.get("type"), str):
            raise ApiError(422, "A webhook event is a JSON object with a type string.")
        with self.server.lock:
            duplicate = webhook_id in self.server.webhooks
            self.server.webhooks.add(webhook_id)
        return self.send(200, {"id": webhook_id, "type": document["type"], "duplicate": duplicate})

    def trace(self, target):
        request_id = self.headers.get("X-Request-ID", "").strip()
        if not REQUEST_ID.fullmatch(request_id):
            with self.server.lock:
                self.server.trace_ids += 1
                request_id = "req-%06d" % self.server.trace_ids
        query = {}
        for name, value in parse_qsl(target.query, keep_blank_values=True):
            query.setdefault(name, "[redacted]" if name.lower() in SENSITIVE_PARAMS else value)
        scheme = (self.headers.get("Authorization") or "").strip().partition(" ")[0]
        log = {"method": self.command, "path": target.path, "query": query, "status": 200,
               "authorization": (scheme + " [redacted]") if scheme else None}
        return self.send(200, {"requestId": request_id, "log": log}, headers=[("X-Request-ID", request_id)])

    def openapi(self, body_error):
        """The OpenAPI 3.1 contract of the products resources, read from openapi.json next to this file."""
        if self.command not in READ_ONLY:
            return self.fail(405, "This resource does not support " + self.command + ".", READ_ONLY)
        if body_error:
            return self.fail(body_error.status, body_error.detail)
        if self.command == "OPTIONS":
            return self.send(204, None, headers=[("Allow", ", ".join(READ_ONLY))])
        if not accepts(self.headers.get("Accept"), "application/json"):
            return self.fail(406, "This resource is only available as application/json.")
        self.send(200, self.server.openapi)

    def schema(self, body_error):
        if self.command not in ALLOW_SCHEMA:
            return self.fail(405, "This resource does not support " + self.command + ".", ALLOW_SCHEMA)
        if body_error:
            return self.fail(body_error.status, body_error.detail)
        if self.command == "OPTIONS":
            return self.send(204, None, headers=[("Allow", ", ".join(ALLOW_SCHEMA))])
        if not accepts(self.headers.get("Accept"), SCHEMA_TYPE):
            return self.fail(406, "This resource is only available as " + SCHEMA_TYPE + ".")
        categories = [c["id"] for c in self.server.data["categories"]]
        self.send(200, product_schema(categories), SCHEMA_TYPE)

    def dispatch(self, target, match, method, document):
        data = self.server.data
        categories = [c["id"] for c in data["categories"]]
        if method == "OPTIONS" and not match:
            return 204, None, []
        if target.path == "/health":
            return 200, {"status": "ok", "apiVersion": API_VERSION}, []
        if target.path == "/products":
            if method != "POST":
                listing, headers = self.list_products(target.query)
                return 200, listing, headers
            key = self.headers.get("Idempotency-Key")
            if key is not None:
                if not IDEMPOTENCY_KEY.fullmatch(key):
                    raise ApiError(400, "Idempotency-Key must be 1 to 255 visible ASCII characters.")
                stored = self.server.idempotency.get(key)
                if stored is not None:
                    if stored[0] != self.body_digest:
                        raise ApiError(422, "This Idempotency-Key was already used with a different request.")
                    return 201, stored[1], [("Location", "/products/%d" % stored[1]["id"]),
                                            ("Idempotent-Replayed", "true")]
            error = validate(document, categories, partial=False)
            if error:
                raise ApiError(422, error)
            if any(p["sku"] == document["sku"] for p in data["products"]):
                raise ApiError(409, "A product with this sku already exists.")
            product = dict(document, id=data["nextId"])
            data["nextId"] += 1
            data["products"].append(product)
            if key is not None:
                # Only successful creations are remembered; failed requests can be fixed and resent.
                self.server.idempotency[key] = (self.body_digest, json.loads(encode(product)))
            return 201, product, [("Location", "/products/%d" % product["id"])]
        product = self.find(int(match.group(1)))
        if product is None:
            raise ApiError(404, "No product has this id.")
        if method == "OPTIONS":
            return 204, None, []
        if method in ("GET", "HEAD"):
            return 200, product, []
        if method == "DELETE":
            data["products"].remove(product)
            return 204, None, []
        error = validate(document, categories, partial=(method == "PATCH"))
        if error:
            raise ApiError(422, error)
        if any(p["sku"] == document.get("sku") and p is not product for p in data["products"]):
            raise ApiError(409, "A product with this sku already exists.")
        product.update({field: document[field] for field in FIELDS if field in document})
        return 200, product, []

    do_GET = do_HEAD = do_POST = do_PUT = do_PATCH = do_DELETE = do_OPTIONS = handle_method

    def log_request(self, code="-", size="-"):
        # The access log never keeps the values of sensitive query parameters.
        parts = self.requestline.split(" ")
        if len(parts) == 3:
            parts[1] = redact_target(parts[1])
        self.log_message('"%s" %s %s', " ".join(parts), getattr(code, "value", code), size)

    def log_message(self, format, *args):
        if self.server.verbose:
            sys.stderr.write("%s %s\n" % (self.log_date_time_string(), format % args))


class InventoryServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, port=0, data=None, verbose=False):
        super().__init__((HOST, port), InventoryHandler)
        # A fresh copy on every start: nothing persists between runs.
        self.data = json.loads(json.dumps(load_data() if data is None else data))
        self.data["nextId"] = max((p["id"] for p in self.data["products"]), default=0) + 1
        self.openapi = json.loads(OPENAPI_FILE.read_text(encoding="utf-8"))
        self.lock = threading.Lock()
        self.idempotency = {}
        self.clock = time.monotonic  # replaced in tests to move time forward
        self.used, self.blocked_until = 0, None
        self.settings, self.settings_version = {"lowStockThreshold": 5}, 1
        self.flaky_calls = self.trace_ids = 0
        self.webhooks = set()
        self.verbose = verbose

    def handle_error(self, request, client_address):
        # A client that gave up (a timeout) closes the socket before the reply is written.
        if not isinstance(sys.exc_info()[1], (BrokenPipeError, ConnectionResetError, ConnectionAbortedError)):
            super().handle_error(request, client_address)

    def server_bind(self):
        # HTTPServer.server_bind calls socket.getfqdn, which can wait for a
        # reverse DNS lookup (seconds on some macOS setups); loopback needs none.
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]

    @property
    def url(self):
        return "http://%s:%d" % (HOST, self.server_address[1])


def start_in_thread(port=0):
    server = InventoryServer(port)
    thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
    thread.start()
    return server, thread


def main(argv=None):
    parser = argparse.ArgumentParser(description="Inventory Practice API (local, fictional data).")
    parser.add_argument("--port", type=int, default=8080, help="port on 127.0.0.1 (default 8080)")
    parser.add_argument("--quiet", action="store_true", help="do not log requests")
    args = parser.parse_args(argv)
    if not 0 <= args.port <= 65535:
        parser.error("port must be between 0 and 65535")
    try:
        server = InventoryServer(args.port, verbose=not args.quiet)
    except OSError as error:
        print("Could not listen on %s:%d: %s" % (HOST, args.port, error), file=sys.stderr)
        return 1
    print("Inventory Practice API %s listening on %s (Ctrl+C to stop)" % (API_VERSION, server.url), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
