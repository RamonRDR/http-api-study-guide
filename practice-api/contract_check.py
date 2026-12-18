"""Check live responses of the Inventory Practice API against an OpenAPI 3.1 contract.

Standard library only (Python 3.12+). It sends a fixed list of requests that
never change data, finds the documented operation and response for each one,
and validates JSON bodies with a small subset of JSON Schema (type, enum, const,
required, properties, additionalProperties, items, minimum, maximum,
minLength, maxLength, pattern, oneOf and local $ref). Annotations such as
description or format are ignored; any other keyword is reported as
unsupported instead of being skipped silently.

Run from the repository root while the Practice API is running:
    python practice-api/contract_check.py
    python practice-api/contract_check.py --contract my-contract.json
Exit code: 0 all checks passed, 1 a response broke the contract, 2 the
contract or the server could not be read.
"""
import argparse
from decimal import Decimal
import json
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

DEFAULT_CONTRACT = Path(__file__).resolve().parent / "openapi.json"
DEFAULT_BASE = "http://127.0.0.1:8080"
# (method, path, JSON body). The writes are invalid on purpose, so nothing changes.
REQUESTS = (
    ("GET", "/health", None),
    ("GET", "/products", None),
    ("GET", "/products?limit=2", None),
    ("GET", "/products/1", None),
    ("GET", "/products/99", None),
    ("GET", "/products?sort=price", None),
    ("POST", "/products", {"sku": "bad"}),
    ("GET", "/lab/settings", None),
    ("PUT", "/lab/settings", {"lowStockThreshold": 8}),
)
TYPES = {"object": dict, "array": list, "string": str, "boolean": bool}


MAX_REFS = 20
KEYWORDS = {"type", "enum", "const", "required", "properties", "additionalProperties", "items", "minimum",
            "maximum", "minLength", "maxLength", "pattern", "oneOf"}
ANNOTATIONS = {"title", "description", "example", "examples", "default", "format", "deprecated", "readOnly",
               "writeOnly", "$comment", "$id", "$schema", "externalDocs", "xml", "discriminator"}


class ContractError(Exception):
    pass


class NoRedirect(HTTPRedirectHandler):
    """Return redirects as responses: a 3XX the contract does not document must fail."""

    def redirect_request(self, *args):
        return None


def reject_constant(name):
    raise ValueError("%s is not JSON" % name)


def decode(raw):
    """Parse a body as strict JSON; fractions stay exact Decimals, so 1290.00000000000001 is not 1290."""
    return json.loads(raw.decode("utf-8"), parse_float=Decimal, parse_constant=reject_constant)


def load_contract(path):
    """Read a contract with the same exact numbers as decode(), so 0.1 in both is equal."""
    return json.loads(Path(path).read_text(encoding="utf-8"), parse_float=Decimal, parse_constant=reject_constant)


def is_number(value):
    return type(value) in (int, float, Decimal)


def exact(number):
    """Compare numbers by the decimal they were written as: a float 0.1 is Decimal 0.1."""
    return Decimal(repr(number)) if type(number) is float else number


def plain(value):
    """Turn decoded Decimals back into JSON-printable numbers for messages."""
    if isinstance(value, Decimal):
        return int(value) if value == value.to_integral_value() else float(value)
    if isinstance(value, list):
        return [plain(item) for item in value]
    if isinstance(value, dict):
        return {key: plain(item) for key, item in value.items()}
    return value


def pointer_target(contract, pointer):
    """Return what one local $ref pointer such as #/components/schemas/Product names."""
    if not isinstance(pointer, str) or not pointer.startswith("#/"):
        raise ContractError("only local $ref values are supported: " + str(pointer))
    node = contract
    for part in pointer[2:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        if not isinstance(node, dict) or part not in node:
            raise ContractError("$ref points nowhere: " + pointer)
        node = node[part]
    return node


def resolve(contract, node):
    """Follow local $ref pointers until a node without one."""
    seen = 0
    while isinstance(node, dict) and "$ref" in node:
        pointer = node["$ref"]
        node = pointer_target(contract, pointer)
        seen += 1
        if seen > MAX_REFS:
            raise ContractError("$ref loop at " + pointer)
    return node


def type_matches(value, name):
    if name == "integer":
        # JSON Schema integers are whole numbers whatever their notation: 2990.0 counts.
        if type(value) is Decimal:
            return value == value.to_integral_value()
        return type(value) is int or (type(value) is float and value.is_integer())
    if name == "number":
        return is_number(value)
    if name == "null":
        return value is None
    return isinstance(value, TYPES.get(name, ())) and not (name != "boolean" and type(value) is bool)


def same(left, right):
    """JSON equality: true is not 1 and false is not 0, but 1 equals 1.0."""
    if isinstance(left, bool) or isinstance(right, bool):
        return type(left) is type(right) and left == right
    if is_number(left) and is_number(right):
        return exact(left) == exact(right)
    if isinstance(left, list) and isinstance(right, list):
        return len(left) == len(right) and all(same(a, b) for a, b in zip(left, right))
    if isinstance(left, dict) and isinstance(right, dict):
        return left.keys() == right.keys() and all(same(left[key], right[key]) for key in left)
    return type(left) is type(right) and left == right


def errors(value, schema, contract, where="$", hops=0):
    """Return the ways value breaks schema, as 'location: reason' strings."""
    if isinstance(schema, dict) and "$ref" in schema:
        # OpenAPI 3.1 keeps keywords beside $ref: check the target and the siblings.
        if hops >= MAX_REFS:
            raise ContractError("$ref loop at " + str(schema["$ref"]))
        siblings = {key: item for key, item in schema.items() if key != "$ref"}
        found = errors(value, pointer_target(contract, schema["$ref"]), contract, where, hops + 1)
        return found + (errors(value, siblings, contract, where, hops) if siblings else [])
    if schema is True:
        return []
    if schema is False:
        return ["%s: no value is allowed here" % where]
    if not isinstance(schema, dict):
        raise ContractError("a schema must be an object or a boolean at " + where)
    unsupported = sorted(key for key in schema if key not in KEYWORDS | ANNOTATIONS and not key.startswith("x-"))
    if unsupported:
        raise ContractError("unsupported schema keyword %s at %s" % (", ".join(unsupported), where))
    found = []
    if "oneOf" in schema:
        results = [errors(value, option, contract, where) for option in schema["oneOf"]]
        matches = sum(not result for result in results)
        if matches == 0:
            closest = min(results, key=len)[0]
            found.append("%s: matches none of %d oneOf schemas; closest: %s" % (where, len(results), closest))
        elif matches > 1:
            found.append("%s: matches %d of %d oneOf schemas, not exactly one" % (where, matches, len(results)))
    if "const" in schema and not same(value, schema["const"]):
        found.append("%s: expected %s" % (where, json.dumps(plain(schema["const"]))))
    if "enum" in schema and not any(same(value, option) for option in schema["enum"]):
        found.append("%s: %s is not one of %s" % (where, json.dumps(plain(value)), json.dumps(plain(schema["enum"]))))
    expected = schema.get("type")
    if expected is not None:
        names = expected if isinstance(expected, list) else [expected]
        if not any(type_matches(value, name) for name in names):
            return found + ["%s: expected %s" % (where, " or ".join(names))]
    if is_number(value):
        if "minimum" in schema and exact(value) < exact(schema["minimum"]):
            found.append("%s: below minimum %s" % (where, schema["minimum"]))
        if "maximum" in schema and exact(value) > exact(schema["maximum"]):
            found.append("%s: above maximum %s" % (where, schema["maximum"]))
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            found.append("%s: shorter than %d characters" % (where, schema["minLength"]))
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            found.append("%s: longer than %d characters" % (where, schema["maxLength"]))
        if "pattern" in schema and not re.search(schema["pattern"], value):
            found.append("%s: does not match %s" % (where, schema["pattern"]))
    if isinstance(value, list) and "items" in schema:
        for index, item in enumerate(value):
            found += errors(item, schema["items"], contract, "%s[%d]" % (where, index))
    if isinstance(value, dict):
        properties = schema.get("properties", {})
        for name in schema.get("required", []):
            if name not in value:
                found.append("%s: missing required %s" % (where, name))
        for name, item in value.items():
            if name in properties:
                found += errors(item, properties[name], contract, where + "." + name)
            elif schema.get("additionalProperties") is False:
                found.append("%s: unexpected property %s" % (where, name))
            elif isinstance(schema.get("additionalProperties"), dict):
                found += errors(item, schema["additionalProperties"], contract, where + "." + name)
    return found


def find_operation(contract, method, path):
    """Find the operation for a path; concrete paths win over templates, then fewer parameters win."""
    matches = []
    for template, item in contract.get("paths", {}).items():
        parts = re.split(r"(\{[^}]+\})", template)
        pattern = "".join("[^/]+" if part.startswith("{") else re.escape(part) for part in parts)
        if re.fullmatch(pattern, path):
            operation = resolve(contract, item).get(method.lower())
            if operation is not None:
                matches.append((len(parts) // 2, operation))
    return min(matches, key=lambda match: match[0])[1] if matches else None


def find_media(content, media_type):
    """Pick the documented media type: exact first, then a type/* range, then */*."""
    for key in (media_type, media_type.split("/")[0] + "/*", "*/*"):
        if key in content:
            return key
    return None


def find_response(contract, operation, status):
    responses = operation.get("responses", {})
    for key in (str(status), "%dXX" % (status // 100), "default"):
        if key in responses:
            return resolve(contract, responses[key])
    return None


def call(base, method, path, body):
    """Send one request, ignoring proxy settings: the practice server is local."""
    opener = build_opener(ProxyHandler({}), NoRedirect())
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = Request(base + path, data=data, method=method, headers=headers)
    try:
        with opener.open(request, timeout=10) as response:
            return response.status, response.headers.get_content_type(), response.read()
    except HTTPError as error:
        with error:
            return error.code, error.headers.get_content_type(), error.read()


def check_one(contract, base, method, path, body):
    label = method + " " + path
    operation = find_operation(contract, method, urlsplit(path).path)
    if operation is None:
        return "SKIP", label + ": not in the contract"
    status, media_type, raw = call(base, method, path, body)
    label += " -> %d" % status
    response = find_response(contract, operation, status)
    if response is None:
        return "FAIL", label + ": status %d is not documented" % status
    content = response.get("content")
    if not content:
        return ("PASS", label) if not raw else ("FAIL", label + ": a body was sent but none is documented")
    documented = find_media(content, media_type)
    if documented is None:
        return "FAIL", label + ": media type %s is not documented" % media_type
    if not (media_type == "application/json" or media_type.endswith("+json")):
        return "PASS", label + " " + media_type + " (body not checked: not JSON)"
    try:
        document = decode(raw)
    except (UnicodeError, ValueError):
        return "FAIL", label + ": the body is not JSON"
    schema = content[documented].get("schema")
    found = [] if schema is None else errors(document, schema, contract)
    if found:
        return "FAIL", label + ": " + "; ".join(found[:3])
    return "PASS", label + " " + media_type


def run(contract_path=DEFAULT_CONTRACT, base=DEFAULT_BASE, out=sys.stdout):
    try:
        contract = load_contract(contract_path)
        if not isinstance(contract, dict) or not str(contract.get("openapi", "")).startswith("3."):
            raise ContractError("not an OpenAPI 3 document")
        counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
        for method, path, body in REQUESTS:
            result, text = check_one(contract, base.rstrip("/"), method, path, body)
            counts[result] += 1
            print(result + " " + text, file=out)
    except URLError as error:  # before OSError, which it extends
        print("Could not reach %s: %s" % (base, error.reason), file=out)
        return 2
    except (OSError, ValueError, ContractError) as error:
        print("Could not read the contract: %s" % error, file=out)
        return 2
    print("Checked %d requests: %d passed, %d failed, %d skipped." % (
        len(REQUESTS), counts["PASS"], counts["FAIL"], counts["SKIP"]), file=out)
    return 1 if counts["FAIL"] else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check the Practice API against an OpenAPI contract.")
    parser.add_argument("--contract", default=str(DEFAULT_CONTRACT), help="OpenAPI JSON file (default: openapi.json)")
    parser.add_argument("--base", default=DEFAULT_BASE, help="server URL (default %s)" % DEFAULT_BASE)
    args = parser.parse_args(argv)
    if urlsplit(args.base).hostname not in ("127.0.0.1", "localhost"):
        parser.error("--base must be the local practice server")
    return run(args.contract, args.base)


if __name__ == "__main__":
    raise SystemExit(main())
