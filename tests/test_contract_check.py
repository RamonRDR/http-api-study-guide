import importlib.util
import io
import json
import re
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from scripts.practice_api_smoke import load_api, load_cases, urllib_call

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("contract_check", ROOT / "practice-api" / "contract_check.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)
api = load_api()
OPENAPI = json.loads((ROOT / "practice-api" / "openapi.json").read_text(encoding="utf-8"))


def template_pattern(template):
    return "".join("[^/]+" if part.startswith("{") else re.escape(part)
                   for part in re.split(r"(\{[^}]+\})", template))


class SchemaSubsetTests(unittest.TestCase):
    def errors(self, value, schema, contract=None):
        return checker.errors(value, schema, contract or {})

    def test_types(self):
        self.assertEqual(self.errors(1, {"type": "integer"}), [])
        self.assertEqual(self.errors(True, {"type": "integer"}), ["$: expected integer"])
        self.assertEqual(self.errors(1.5, {"type": "integer"}), ["$: expected integer"])
        self.assertEqual(self.errors(1.5, {"type": "number"}), [])
        self.assertEqual(self.errors(False, {"type": "number"}), ["$: expected number"])
        self.assertEqual(self.errors(None, {"type": ["string", "null"]}), [])
        self.assertEqual(self.errors(0, {"type": ["string", "null"]}), ["$: expected string or null"])
        self.assertEqual(self.errors(True, {"type": "boolean"}), [])
        self.assertEqual(self.errors({}, {"type": "array"}), ["$: expected array"])

    def test_values(self):
        self.assertEqual(self.errors("x", {"enum": ["a", "b"]}), ['$: "x" is not one of ["a", "b"]'])
        self.assertEqual(self.errors("ok", {"const": "ok"}), [])
        self.assertEqual(self.errors(-1, {"minimum": 0, "maximum": 5}), ["$: below minimum 0"])
        self.assertEqual(self.errors(6, {"minimum": 0, "maximum": 5}), ["$: above maximum 5"])
        self.assertEqual(self.errors("", {"minLength": 1}), ["$: shorter than 1 characters"])
        self.assertEqual(self.errors("abc", {"maxLength": 2}), ["$: longer than 2 characters"])
        self.assertEqual(self.errors("ab-1", {"pattern": "^[A-Z]"}), ["$: does not match ^[A-Z]"])

    def test_objects_arrays_and_locations(self):
        schema = {"type": "object", "required": ["a", "b"], "additionalProperties": False,
                  "properties": {"a": {"type": "array", "items": {"type": "integer"}}, "b": {"type": "string"}}}
        self.assertEqual(self.errors({"a": [1, "2"], "c": 0}, schema),
                         ["$: missing required b", "$.a[1]: expected integer", "$: unexpected property c"])

    def test_refs_and_one_of(self):
        contract = {"components": {"schemas": {"N": {"type": "integer"}, "S": {"type": "string"},
                                               "Loop": {"$ref": "#/components/schemas/Loop"}}}}
        one_of = {"oneOf": [{"$ref": "#/components/schemas/N"}, {"$ref": "#/components/schemas/S"}]}
        self.assertEqual(self.errors(1, one_of, contract), [])
        self.assertEqual(self.errors(None, one_of, contract),
                         ["$: matches none of 2 oneOf schemas; closest: $: expected integer"])
        self.assertEqual(self.errors(1, {"oneOf": [{"type": "integer"}, {"minimum": 0}]}),
                         ["$: matches 2 of 2 oneOf schemas, not exactly one"])
        for ref in ("#/components/schemas/Missing", "other.json#/x", "#/components/schemas/Loop"):
            with self.subTest(ref=ref):
                with self.assertRaises(checker.ContractError):
                    self.errors(1, {"$ref": ref}, contract)

    def test_whole_valued_numbers_are_integers(self):
        for value in (2990.0, 2.99e3, -0.0):
            with self.subTest(value=value):
                self.assertEqual(self.errors(value, {"type": "integer"}), [])
        for value in (2990.5, float("inf"), float("nan"), "2990"):
            with self.subTest(value=value):
                self.assertEqual(self.errors(value, {"type": "integer"}), ["$: expected integer"])

    def test_enum_and_const_keep_booleans_apart_from_numbers(self):
        self.assertEqual(self.errors(True, {"enum": [1, 2]}), ["$: true is not one of [1, 2]"])
        self.assertEqual(self.errors(0, {"const": False}), ["$: expected false"])
        self.assertEqual(self.errors([1], {"const": [True]}), ["$: expected [true]"])
        self.assertEqual(self.errors({"a": False}, {"enum": [{"a": 0}]}), ['$: {"a": false} is not one of [{"a": 0}]'])
        self.assertEqual(self.errors(1.0, {"enum": [1]}), [])
        self.assertEqual(self.errors({"a": [True, 2]}, {"const": {"a": [True, 2.0]}}), [])

    def test_schema_valued_additional_properties(self):
        schema = {"type": "object", "properties": {"id": {"type": "integer"}},
                  "additionalProperties": {"type": "string"}}
        self.assertEqual(self.errors({"id": 1, "note": "ok"}, schema), [])
        self.assertEqual(self.errors({"id": 1, "note": 5}, schema), ["$.note: expected string"])
        self.assertEqual(self.errors({"x": 1}, {"additionalProperties": {"$ref": "#/S"}}, {"S": {"type": "string"}}),
                         ["$.x: expected string"])
        self.assertEqual(self.errors({"x": 1}, {"additionalProperties": True}), [])

    def test_ref_siblings_are_checked_too(self):
        contract = {"components": {"schemas": {
            "P": {"type": "object", "properties": {"id": {"type": "integer"}}},
            "Tagged": {"$ref": "#/components/schemas/P", "required": ["tag"]},
            "A": {"$ref": "#/components/schemas/B", "required": ["a"]},
            "B": {"$ref": "#/components/schemas/A", "required": ["b"]}}}}
        schema = {"$ref": "#/components/schemas/P", "required": ["missingField"]}
        self.assertEqual(self.errors({"id": 1}, schema, contract), ["$: missing required missingField"])
        self.assertEqual(self.errors({"id": "1", "missingField": 0}, schema, contract), ["$.id: expected integer"])
        self.assertEqual(self.errors({"id": 1}, {"$ref": "#/components/schemas/Tagged", "maxLength": 3}, contract),
                         ["$: missing required tag"])
        with self.assertRaises(checker.ContractError):
            self.errors({}, {"$ref": "#/components/schemas/A"}, contract)

    def test_unsupported_keywords_are_reported_not_skipped(self):
        for schema in ({"type": "array", "minItems": 1}, {"allOf": [{"type": "string"}]},
                       {"properties": {"a": {"exclusiveMinimum": 0}}}, {"$ref": "#/S", "anyOf": []}):
            with self.subTest(schema=schema):
                with self.assertRaises(checker.ContractError) as caught:
                    self.errors({"a": 1}, schema, {"S": {}})
                self.assertIn("unsupported schema keyword", str(caught.exception))
        annotated = {"type": "string", "description": "d", "format": "uri", "example": "x", "x-note": 1}
        self.assertEqual(self.errors("s", annotated), [])

    def test_operation_and_response_lookup(self):
        self.assertIs(checker.find_operation(OPENAPI, "GET", "/products/12"), OPENAPI["paths"]["/products/{id}"]["get"])
        self.assertIsNone(checker.find_operation(OPENAPI, "GET", "/products/12/x"))
        self.assertIsNone(checker.find_operation(OPENAPI, "HEAD", "/products"))
        operation = {"responses": {"200": {"description": "a"}, "4XX": {"description": "b"},
                                   "default": {"description": "c"}}}
        self.assertEqual(checker.find_response({}, operation, 200)["description"], "a")
        self.assertEqual(checker.find_response({}, operation, 404)["description"], "b")
        self.assertEqual(checker.find_response({}, operation, 503)["description"], "c")

    def test_concrete_paths_win_over_templates(self):
        concrete = {"responses": {"200": {"description": "one"}}}
        paths = {"/products/{id}": {"get": {"responses": {}}}, "/products/1": {"get": concrete},
                 "/a/{x}/{y}": {"get": {"responses": {}}}, "/a/b/{y}": {"get": {"description": "fewer"}}}
        contract = {"paths": paths}
        self.assertIs(checker.find_operation(contract, "GET", "/products/1"), concrete)
        self.assertIs(checker.find_operation(contract, "GET", "/products/2"), paths["/products/{id}"]["get"])
        self.assertIs(checker.find_operation(contract, "GET", "/a/b/c"), paths["/a/b/{y}"]["get"])

    def test_media_type_ranges(self):
        content = {"application/*": {"schema": {"type": "object"}}, "*/*": {}}
        self.assertEqual(checker.find_media(content, "application/json"), "application/*")
        self.assertEqual(checker.find_media(content, "text/plain"), "*/*")
        self.assertEqual(checker.find_media({"application/json": {}, "application/*": {}}, "application/json"),
                         "application/json")
        self.assertIsNone(checker.find_media({"text/*": {}}, "application/json"))

    def test_boolean_schemas_and_nullable(self):
        self.assertEqual(checker.errors(1, True, {}), [])
        self.assertEqual(checker.errors(1, False, {}), ["$: no value is allowed here"])
        self.assertEqual(checker.errors({"a": 1}, {"additionalProperties": False, "properties": {"a": True}}, {}), [])
        self.assertEqual(checker.errors({"b": 1}, {"properties": {"b": False}}, {}), ["$.b: no value is allowed here"])
        with self.assertRaises(checker.ContractError):
            checker.errors(None, {"type": "string", "nullable": True}, {})

    def test_only_the_local_server_can_be_checked(self):
        with self.assertRaises(SystemExit):
            with unittest.mock.patch("sys.stderr", io.StringIO()):
                checker.main(["--base", "http://example.com"])


class DecodingAndRedirectTests(unittest.TestCase):
    def test_numbers_keep_their_precision(self):
        document = checker.decode(b'{"priceCents": 1290.00000000000001, "whole": 2990.0, "rate": 0.1}')
        integer = {"type": "integer"}
        self.assertEqual(checker.errors(document["priceCents"], integer, {}), ["$: expected integer"])
        self.assertEqual(checker.errors(document["whole"], integer, {}), [])
        self.assertEqual(checker.errors(document["rate"], {"type": "number", "maximum": 0.1}, {}), [])
        self.assertEqual(checker.errors(checker.decode(b"1290.00000000000001"), {"maximum": 1290}, {}),
                         ["$: above maximum 1290"])
        self.assertEqual(checker.errors(document["whole"], {"enum": [2990]}, {}), [])
        self.assertEqual(checker.errors(document["rate"], {"enum": ["x"]}, {}), ['$: 0.1 is not one of ["x"]'])

    def test_contract_and_response_numbers_compare_exactly(self):
        value = checker.decode(b"0.1")
        for schema in ({"const": 0.1}, {"enum": [0.1]}, {"minimum": 0.1}, {"maximum": 0.1}, {"type": "number"}):
            with self.subTest(schema=schema):
                self.assertEqual(checker.errors(value, schema, {}), [])
        self.assertEqual(checker.errors(checker.decode(b'[0.1, {"a": 0.25}]'), {"const": [0.1, {"a": 0.25}]}, {}), [])
        self.assertEqual(checker.errors(checker.decode(b"0.10000000000000001"), {"maximum": 0.1}, {}),
                         ["$: above maximum 0.1"])
        with tempfile.TemporaryDirectory() as folder:
            contract = Path(folder) / "c.json"
            contract.write_text('{"openapi": "3.1.0", "x": {"const": 0.1}}', encoding="utf-8")
            loaded = checker.load_contract(contract)
        self.assertEqual(checker.errors(value, loaded["x"], loaded), [])

    def test_non_json_constants_are_not_json(self):
        for raw in (b"NaN", b"Infinity", b"-Infinity", b'{"a": [NaN]}'):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    checker.decode(raw)

    def test_redirects_are_checked_not_followed(self):
        import http.server
        import threading

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                if self.path == "/target":
                    body = b'{"status":"ok"}'
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                else:
                    self.send_response(302)
                    self.send_header("Location", "/target")
                    self.send_header("Content-Length", "0")
                    self.end_headers()

            def log_message(self, *args):
                pass

        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            base = "http://127.0.0.1:%d" % server.server_address[1]
            self.assertEqual(checker.call(base, "GET", "/health", None)[0], 302)
            result, text = checker.check_one(OPENAPI, base, "GET", "/health", None)
            self.assertEqual((result, text), ("FAIL", "GET /health -> 302: status 302 is not documented"))
        finally:
            server.shutdown()
            server.server_close()


class OpenApiDocumentTests(unittest.TestCase):
    def test_document_matches_the_server(self):
        self.assertEqual(OPENAPI["openapi"], "3.1.0")
        self.assertEqual(OPENAPI["info"]["version"], api.API_VERSION)
        categories = [c["id"] for c in api.load_data()["categories"]]
        self.assertEqual(OPENAPI["components"]["schemas"]["ProductInput"]["properties"],
                         api.product_schema(categories)["properties"])
        allow = {"/health": api.ALLOW_HEALTH, "/products": api.ALLOW_COLLECTION, "/products/{id}": api.ALLOW_ITEM}
        self.assertEqual(set(OPENAPI["paths"]), set(allow))
        for path, methods in allow.items():
            documented = {m.upper() for m in OPENAPI["paths"][path] if m != "parameters"}
            self.assertEqual(documented, set(methods) - {"HEAD", "OPTIONS"}, path)

    def test_every_status_in_the_contract_cases_is_documented(self):
        for case in load_cases():
            path = case["path"].split("?")[0]
            for template, item in OPENAPI["paths"].items():
                operation = item.get(case["method"].lower())
                if operation and re.fullmatch(template_pattern(template), path):
                    with self.subTest(case=case["name"]):
                        self.assertIn(str(case["status"]), operation["responses"])

    def test_every_documented_example_validates(self):
        """Seeded products, a list and a page satisfy their schemas."""
        products = api.load_data()["products"]
        schemas = {"Product": products[0], "ProductList": {"items": products, "count": len(products)},
                   "Health": {"status": "ok", "apiVersion": api.API_VERSION}}
        for name, value in schemas.items():
            with self.subTest(schema=name):
                self.assertEqual(checker.errors(value, {"$ref": "#/components/schemas/" + name}, OPENAPI), [])


class LiveCheckTests(unittest.TestCase):
    def setUp(self):
        self.server, self.thread = api.start_in_thread()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(10)

    def test_default_contract_passes_and_changes_nothing(self):
        out = io.StringIO()
        self.assertEqual(checker.run(base=self.server.url, out=out), 0)
        self.assertIn("Checked 9 requests: 7 passed, 0 failed, 2 skipped.", out.getvalue())
        _, headers, _ = urllib_call(self.server.url, {"method": "GET", "path": "/lab/settings"})
        self.assertEqual(headers["etag"], '"settings-v1"')
        _, _, body = urllib_call(self.server.url, {"method": "GET", "path": "/products"})
        self.assertEqual(json.loads(body)["count"], 6)

    def test_undocumented_status_and_media_type_fail(self):
        contract = json.loads(json.dumps(OPENAPI))
        del contract["paths"]["/products/{id}"]["get"]["responses"]["404"]
        contract["paths"]["/health"]["get"]["responses"]["200"]["content"] = {"text/plain": {}}
        out = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "contract.json"
            path.write_text(json.dumps(contract), encoding="utf-8")
            self.assertEqual(checker.run(path, self.server.url, out), 1)
        self.assertIn("FAIL GET /products/99 -> 404: status 404 is not documented", out.getvalue())
        self.assertIn("FAIL GET /health -> 200: media type application/json is not documented", out.getvalue())

    def test_unreadable_contract_and_server(self):
        out = io.StringIO()
        self.assertEqual(checker.run(ROOT / "README.md", self.server.url, out), 2)
        self.assertIn("Could not read the contract", out.getvalue())
        port = self.server.server_address[1]
        self.tearDown()
        out = io.StringIO()
        self.assertEqual(checker.run(base="http://127.0.0.1:%d" % port, out=out), 2)
        self.assertIn("Could not reach", out.getvalue())
        self.setUp()


if __name__ == "__main__":
    unittest.main()
