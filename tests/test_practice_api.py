import base64
import http.client
import json
import socket
import unittest
from unittest.mock import patch

from scripts import http_smoke as smoke_http
from scripts import practice_api_smoke as smoke
from scripts.practice_api_smoke import check, load_api, load_cases, parse_header_dump, urllib_call

api = load_api()


class PracticeApiTests(unittest.TestCase):
    def setUp(self):
        self.server, self.thread = api.start_in_thread()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(10)

    def test_server_start_skips_reverse_dns(self):
        import socket
        with patch.object(socket, "getfqdn", side_effect=AssertionError("reverse DNS lookup")):
            other = api.InventoryServer(0)
            other.server_close()
            server, thread = smoke_http.start_server()
            server.shutdown()
            server.server_close()
            thread.join(10)

    def test_binds_loopback_only(self):
        self.assertEqual(self.server.server_address[0], "127.0.0.1")
        self.assertTrue(self.server.url.startswith("http://127.0.0.1:"))

    def test_contract_cases_pass_with_urllib(self):
        for case in load_cases():
            with self.subTest(case=case["name"]):
                self.assertEqual(check(case, *urllib_call(self.server.url, case)), [])

    def test_contract_cases_cover_success_and_errors(self):
        statuses = sorted({case["status"] for case in load_cases()})
        # 0 is the case whose client times out on purpose (curl exit code 28).
        self.assertEqual(statuses, [0, 200, 201, 202, 204, 301, 304, 308, 400, 401, 403, 404, 405, 406, 409, 412, 415,
                                    422, 428, 429, 500, 502, 503, 504])
        names = [case["name"] for case in load_cases()]
        self.assertEqual(len(names), len(set(names)))

    def raw_exchange(self, request):
        host, port = self.server.server_address[:2]
        with socket.create_connection((host, port), timeout=10) as sock:
            sock.sendall(request)
            sock.shutdown(socket.SHUT_WR)
            data = b""
            while chunk := sock.recv(65536):
                data += chunk
        return data

    def test_server_header_has_no_trailing_space(self):
        connection = http.client.HTTPConnection(*self.server.server_address[:2], timeout=10)
        try:
            connection.request("GET", "/health")
            response = connection.getresponse()
            response.read()
            self.assertEqual(response.getheader("Server"), "InventoryPracticeAPI/" + api.API_VERSION)
            self.assertIn(b"Server: InventoryPracticeAPI/" + api.API_VERSION.encode() + b"\r\n",
                          self.raw_exchange(b"GET /health HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n"))
        finally:
            connection.close()

    def test_small_body_is_drained_and_connection_reused(self):
        connection = http.client.HTTPConnection(*self.server.server_address[:2], timeout=10)
        try:
            connection.request("DELETE", "/products", body=b"x" * 70000)
            first = connection.getresponse()
            first.read()
            self.assertEqual(first.status, 405)
            self.assertIsNone(first.getheader("Connection"))
            connection.request("GET", "/health")
            second = connection.getresponse()
            self.assertEqual(second.status, 200)
            self.assertEqual(json.loads(second.read())["status"], "ok")
        finally:
            connection.close()

    def test_unconsumable_bodies_close_the_connection(self):
        follow = b"GET /health HTTP/1.1\r\nHost: x\r\n\r\n"
        oversized = str(api.MAX_BODY + 1).encode()
        requests = {
            "oversized": b"DELETE /products HTTP/1.1\r\nHost: x\r\nContent-Length: " + oversized
                         + b"\r\n\r\nxGET",
            "chunked": b"DELETE /products HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked"
                       b"\r\n\r\n4\r\nxGET\r\n0\r\n\r\n",
            "invalid-length": b"DELETE /products HTTP/1.1\r\nHost: x\r\nContent-Length: 1x\r\n\r\nx",
            "duplicate-length": b"DELETE /products HTTP/1.1\r\nHost: x\r\nContent-Length: 1"
                                b"\r\nContent-Length: 1\r\n\r\nx",
        }
        for name, request in requests.items():
            with self.subTest(case=name):
                data = self.raw_exchange(request + follow)
                self.assertTrue(data.startswith(b"HTTP/1.1 405 "), data[:40])
                self.assertIn(b"\r\nConnection: close\r\n", data)
                self.assertEqual(data.count(b"HTTP/1.1 "), 1, data)
        # A body cut short by the client end closes the connection too.
        data = self.raw_exchange(b"DELETE /products HTTP/1.1\r\nHost: x\r\nContent-Length: 10\r\n\r\nxx")
        self.assertTrue(data.startswith(b"HTTP/1.1 405 "))
        self.assertIn(b"\r\nConnection: close\r\n", data)

    def test_write_body_framing_errors(self):
        head = b"POST /products HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\n"
        requests = {
            411: head + b"Transfer-Encoding: chunked\r\n\r\n2\r\n{}\r\n0\r\n\r\n",
            413: head + b"Content-Length: " + str(api.MAX_BODY + 1).encode() + b"\r\n\r\n{}",
            400: head + b"Content-Length: 2x\r\n\r\n{}",
        }
        for status, request in requests.items():
            with self.subTest(status=status):
                data = self.raw_exchange(request)
                self.assertTrue(data.startswith(b"HTTP/1.1 %d " % status), data[:40])
                self.assertIn(b"\r\nConnection: close\r\n", data)
        self.assertEqual(len(self.server.data["products"]), 6)

    def test_framing_errors_never_reach_a_mutation(self):
        requests = (
            b"DELETE /products/6 HTTP/1.1\r\nHost: x\r\nContent-Length: invalid\r\n\r\n",
            b"DELETE /products/6 HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n",
            b"DELETE /products/6 HTTP/1.1\r\nHost: x\r\nContent-Length: " + str(api.MAX_BODY + 1).encode()
            + b"\r\n\r\n",
            b"DELETE /products/6 HTTP/1.1\r\nHost: x\r\nContent-Length: 5\r\n\r\nab",
            b"GET /products/6 HTTP/1.1\r\nHost: x\r\nContent-Length: 1\r\nContent-Length: 1\r\n\r\nx",
        )
        for request in requests:
            with self.subTest(request=request[:60]):
                data = self.raw_exchange(request)
                self.assertRegex(data[:13], rb"HTTP/1.1 4(00|11|13)")
                self.assertIn(b"\r\nConnection: close\r\n", data)
        self.assertIsNotNone(next((p for p in self.server.data["products"] if p["id"] == 6), None))

    def test_lone_surrogates_are_rejected_and_state_stays_readable(self):
        bodies = ('{"name": "\\ud800"}', '{"\\udc00": 1}',
                  '{"sku":"TOL-009","name":"\\udfff","category":"tools","priceCents":1,"quantity":1}')
        for method, path, body in (("PATCH", "/products/1", bodies[0]), ("PATCH", "/products/1", bodies[1]),
                                   ("POST", "/products", bodies[2]), ("PUT", "/products/1", bodies[2])):
            with self.subTest(method=method, body=body):
                status, _, payload = self.post(body, method=method, path=path)
                self.assertEqual((status, payload["detail"]), (400, "Request body is not valid JSON."))
        status, _, body = urllib_call(self.server.url, {"method": "GET", "path": "/products"})
        self.assertEqual((status, json.loads(body)["count"]), (200, 6))
        self.assertEqual(json.loads(urllib_call(self.server.url, {"method": "GET", "path": "/products/1"})[2])["name"],
                         "USB-C cable 1 m")

    def test_reason_phrases_do_not_depend_on_python_version(self):
        body = b'{"quantity": 1}'
        data = self.raw_exchange(b"PUT /products/1 HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\n"
                                 b"Content-Length: " + str(len(body)).encode() + b"\r\nConnection: close\r\n\r\n" + body)
        self.assertTrue(data.startswith(b"HTTP/1.1 422 Unprocessable Content\r\n"), data[:50])
        data = self.raw_exchange(b"POST /products HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\n"
                                 b"Content-Length: " + str(api.MAX_BODY + 1).encode() + b"\r\n\r\n")
        self.assertTrue(data.startswith(b"HTTP/1.1 413 Content Too Large\r\n"), data[:50])
        self.assertEqual(set(api.REASONS), {200, 201, 202, 204, 301, 302, 303, 304, 307, 308} | set(api.TITLES))
        self.assertLessEqual(set(api.LAB_CODES), set(api.REASONS))

    def test_accept_header_matching(self):
        cases = {None: True, "": True, "*/*": True, "application/json": True, "application/*": True,
                 "APPLICATION/JSON": True, "text/html, */*;q=0.1": True, "text/html": False,
                 "text/*": False, "application/json;q=0, */*": False, "*/*;q=0": False,
                 "application/json;q=abc": False, "application/json;q=2": False,
                 "application/*;q=0, application/json": True, " , application/json": True,
                 "application/json;version=2;q=0, application/json": True,
                 "application/json;version=2": False, "application/json;charset=UTF-8": True,
                 'application/json;charset="utf-8";q=0': False, "application/json;charset=latin-1": False,
                 "application/json;q=0.5;ext=1": True,
                 "application/json;q=0, application/json;charset=utf-8;q=1": True,
                 "application/json;q=1, application/json;charset=utf-8;q=0": False}
        for header, expected in cases.items():
            with self.subTest(header=header):
                self.assertIs(api.accepts(header, "application/json"), expected)

    def test_not_acceptable_only_for_reads(self):
        for method, path in (("GET", "/products"), ("HEAD", "/products/1"), ("GET", "/products/99")):
            with self.subTest(method=method, path=path):
                status, headers, _ = urllib_call(self.server.url, {
                    "method": method, "path": path, "requestHeaders": {"Accept": "text/csv"}})
                self.assertEqual((status, headers["content-type"]), (406, "application/problem+json"))
        status, _, _ = urllib_call(self.server.url, {"method": "OPTIONS", "path": "/products",
                                                     "requestHeaders": {"Accept": "text/csv"}})
        self.assertEqual(status, 204)
        valid = {"sku": "TOL-009", "name": "Pliers", "category": "tools", "priceCents": 100, "quantity": 1}
        case = {"method": "POST", "path": "/products", "requestBody": json.dumps(valid),
                "requestHeaders": {"Content-Type": "application/json", "Accept": "text/csv"}}
        self.assertEqual(urllib_call(self.server.url, case)[0], 201)

    def test_schema_matches_server_validation(self):
        schema = api.product_schema(["cables", "storage", "tools"])
        self.assertEqual(schema["required"], list(api.FIELDS))
        self.assertEqual(set(schema["properties"]), set(api.FIELDS))
        self.assertEqual(schema["properties"]["sku"]["pattern"], "^" + api.SKU.pattern + "$")
        self.assertEqual(schema["properties"]["category"]["enum"],
                         [c["id"] for c in self.server.data["categories"]])
        for field in ("priceCents", "quantity"):
            self.assertEqual(schema["properties"][field]["maximum"], api.MAX_NUMBER)
        self.assertFalse(schema["additionalProperties"])

    def echo(self, body, content_type):
        return self.post(body, content_type, path="/lab/echo")

    def test_echo_rejects_malformed_bodies_without_state_change(self):
        before = json.dumps(self.server.data, sort_keys=True)
        cases = [("a=%FF", "application/x-www-form-urlencoded", "x-www-form-urlencoded"),
                 ("caf\u00e9=1", "application/x-www-form-urlencoded", "x-www-form-urlencoded"),
                 ("a", "multipart/form-data; boundary=zz", "multipart/form-data"),
                 ('--zz\r\nContent-Disposition: form-data\r\n\r\nx\r\n--zz--\r\n',
                  "multipart/form-data; boundary=zz", "multipart/form-data"),
                 ('--zz\r\nContent-Disposition: attachment; name="a"\r\n\r\nx\r\n--zz--\r\n',
                  "multipart/form-data; boundary=zz", "multipart/form-data")]
        for body, content_type, kind in cases:
            with self.subTest(body=body):
                status, _, payload = self.echo(body, content_type)
                self.assertEqual(status, 400)
                self.assertIn(kind, payload["detail"])
        status, _, payload = self.echo("", "application/x-www-form-urlencoded")
        self.assertEqual((status, payload), (200, {"mediaType": "application/x-www-form-urlencoded", "fields": {}}))
        self.assertEqual(json.dumps(self.server.data, sort_keys=True), before)

    def test_echo_multipart_non_utf8_value_and_utf8_names(self):
        bad = b'--zz\r\nContent-Disposition: form-data; name="a"\r\n\r\n\xff\r\n--zz--\r\n'
        good = ('--zz\r\nContent-Disposition: form-data; name="pe\u00e7a"\r\n\r\nfor\u00e7a\r\n'
                '--zz\r\nContent-Disposition: form-data; name="f"; filename="nota\u00e7\u00e3o.txt"\r\n'
                'Content-Type: text/plain\r\n\r\nabc\r\n--zz--\r\n').encode("utf-8")
        for raw, expected in ((bad, 400), (good, 200)):
            data = self.raw_exchange(b"POST /lab/echo HTTP/1.1\r\nHost: x\r\n"
                                     b"Content-Type: multipart/form-data; boundary=zz\r\n"
                                     b"Content-Length: " + str(len(raw)).encode() + b"\r\nConnection: close\r\n\r\n" + raw)
            self.assertTrue(data.startswith(b"HTTP/1.1 %d " % expected), data[:40])
        report = json.loads(data.split(b"\r\n\r\n", 1)[1])
        self.assertEqual(report["fields"], {"pe\u00e7a": ["for\u00e7a"]})
        self.assertEqual(report["files"], [{"field": "f", "filename": "nota\u00e7\u00e3o.txt",
                                            "contentType": "text/plain", "size": 3}])

    def test_overflowing_numbers_are_rejected(self):
        for body in ('{"n":1e400}', '{"n":-1e400}', '[1e999]'):
            with self.subTest(body=body):
                status, _, payload = self.echo(body, "application/json")
                self.assertEqual((status, payload["detail"]), (400, "Request body is not valid JSON."))
        status, _, payload = self.echo('{"n":1e308}', "application/json")
        self.assertEqual((status, payload["json"]), (200, {"n": 1e308}))

    def test_whole_number_floats_are_integers_like_json_schema(self):
        valid = {"sku": "TOL-009", "name": "Pliers", "category": "tools", "priceCents": 100, "quantity": 1}
        body = json.dumps(valid).replace('"priceCents": 100', '"priceCents": 1.89e3').replace(
            '"quantity": 1', '"quantity": 12.0')
        status, _, created = self.post(body)
        self.assertEqual((status, created["priceCents"], created["quantity"]), (201, 1890, 12))
        self.assertIs(type(self.server.data["products"][-1]["priceCents"]), int)
        for value in ("18.9", "1e9", "true", "1e-400", "0.99999999999999999", "7.0000000000000001",
                      "1e-9999999999999999999", "12.00010e3"):
            with self.subTest(value=value):
                status, _, payload = self.post('{"quantity": %s}' % value, "application/merge-patch+json",
                                               method="PATCH", path="/products/1")
                self.assertEqual(status, 422)
        status, _, patched = self.post('{"quantity": 7.0}', "application/merge-patch+json",
                                       method="PATCH", path="/products/1")
        self.assertEqual((status, patched["quantity"]), (200, 7))

    def test_whole_number_text(self):
        cases = {"2.99e3": True, "2990.0": True, "-0.0e5": True, "100e-2": True, "12.0001e4": True,
                 "1e-400": False, "0.99999999999999999": False, "15e-1": False, "12.00010e3": False,
                 "1e-9999999999999999999": False, "0e-99999999999999999999999": True}
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertIs(api.whole_number_text(text), expected)

    def test_huge_exponent_echo(self):
        status, _, payload = self.echo('{"n":1e-9999999999999999999}', "application/json")
        self.assertEqual((status, payload["json"]), (200, {"n": 0.0}))

    def test_byte_order_mark_is_invalid_json(self):
        status, _, payload = self.echo("\ufeff{}", "application/json")
        self.assertEqual((status, payload["detail"]), (400, "Request body is not valid JSON."))

    def test_charset_parameter(self):
        valid = {"sku": "TOL-009", "name": "Pliers", "category": "tools", "priceCents": 100, "quantity": 1}
        status, _, _ = self.post(json.dumps(valid), "application/json; charset=UTF-8")
        self.assertEqual(status, 201)
        status, _, _ = self.post('{"quantity": 2}', 'application/merge-patch+json; charset="utf-8"',
                                 method="PATCH", path="/products/1")
        self.assertEqual(status, 200)
        status, _, payload = self.post('{"quantity": 3}', "application/merge-patch+json; charset=latin1",
                                       method="PATCH", path="/products/1")
        self.assertEqual((status, payload["detail"]), (415, "Send text as UTF-8."))
        self.assertEqual(self.server.data["products"][0]["quantity"], 2)

    def test_echo_and_schema_framing_errors_close_the_connection(self):
        for path in ("/lab/echo", "/schemas/product"):
            data = self.raw_exchange(("POST %s HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n"
                                      % path).encode())
            expected = b"411" if path == "/lab/echo" else b"405"
            self.assertTrue(data.startswith(b"HTTP/1.1 " + expected), data[:40])
            self.assertIn(b"Connection: close", data)

    def get_json(self, path):
        status, headers, raw = urllib_call(self.server.url, {"method": "GET", "path": path})
        return status, headers, json.loads(raw)

    def test_cursor_pages_visit_every_product_once_in_every_order(self):
        for field in api.SORT_FIELDS:
            for sort in (field, "-" + field):
                with self.subTest(sort=sort):
                    seen, path = [], "/products?sort=%s&limit=4" % sort
                    while path:
                        status, headers, page = self.get_json(path)
                        self.assertEqual(status, 200)
                        seen += [p["id"] for p in page["items"]]
                        path = page["next"]
                        self.assertEqual(headers.get("link"), None if path is None else '<%s>; rel="next"' % path)
                    _, _, full = self.get_json("/products?sort=" + sort)
                    self.assertEqual(seen, [p["id"] for p in full["items"]])

    def test_cursor_survives_a_delete_and_offset_skips(self):
        _, _, first = self.get_json("/products?limit=2")
        urllib_call(self.server.url, {"method": "DELETE", "path": "/products/1"})
        _, _, by_cursor = self.get_json(first["next"])
        _, _, by_offset = self.get_json("/products?limit=2&offset=2")
        self.assertEqual([p["id"] for p in by_cursor["items"]], [3, 4])
        self.assertEqual([p["id"] for p in by_offset["items"]], [4, 5])

    def test_malformed_cursors_are_400(self):
        import base64
        def token(raw):
            return base64.urlsafe_b64encode(raw.encode()).decode().rstrip("=")
        _, _, first = self.get_json("/products?limit=2")
        other_query = first["next"].replace("limit=2", "category=tools&limit=2")
        for path in ("/products?limit=2&cursor=" + token('{"f":"","k":["x",1]}'),
                     "/products?limit=2&cursor=" + token('{"f":"","k":[1]}'),
                     "/products?limit=2&cursor=" + token("[1, 2]"),
                     "/products?limit=2&cursor=%C3%A7", other_query):
            with self.subTest(path=path):
                status, _, payload = self.get_json(path)
                self.assertEqual((status, payload["detail"]), (400, "Parameter cursor is not valid for this query."))

    def test_list_parameter_validation(self):
        cases = {"limit=0": "limit", "limit=abc": "limit", "offset=-1": "offset",
                 "minPriceCents=1.5": "minPriceCents", "maxPriceCents=100000001": "maxPriceCents",
                 "sort=--id": "sort", "sort=price": "sort", "limit=1&limit=2": "limit",
                 "limit=" + "9" * 4301: "limit", "offset=" + "1" * 5000: "offset",
                 "minPriceCents=" + "9" * 4301: "minPriceCents"}
        for query, name in cases.items():
            with self.subTest(query=query):
                status, _, payload = self.get_json("/products?" + query)
                self.assertEqual(status, 400)
                self.assertIn(name, payload["detail"])

    def test_deeply_nested_cursor_is_rejected(self):
        nested = ("[" * 10000 + "0" + "]" * 10000).encode("ascii")
        token = base64.urlsafe_b64encode(nested).decode("ascii").rstrip("=")
        status, _, payload = self.get_json("/products?limit=2&cursor=" + token)
        self.assertEqual(status, 400)
        self.assertEqual(payload["detail"], "Parameter cursor is not valid for this query.")

    def test_leading_zeros_in_list_parameters(self):
        status, _, payload = self.get_json("/products?limit=" + "0" * 5000 + "2")
        self.assertEqual((status, payload["limit"], payload["count"]), (200, 2, 2))

    def test_idempotency_remembers_only_successes(self):
        bad = {"sku": "bad", "name": "Pliers", "category": "tools", "priceCents": 1, "quantity": 1}
        good = dict(bad, sku="TOL-009")
        headers = {"Content-Type": "application/json", "Idempotency-Key": "k-1"}
        def post(document):
            case = {"method": "POST", "path": "/products", "requestBody": json.dumps(document),
                    "requestHeaders": headers}
            status, response_headers, raw = urllib_call(self.server.url, case)
            return status, response_headers, json.loads(raw)
        self.assertEqual(post(bad)[0], 422)
        status, first_headers, created = post(good)
        self.assertEqual((status, created["id"]), (201, 7))
        self.assertNotIn("idempotent-replayed", first_headers)
        status, replay_headers, replayed = post(good)
        self.assertEqual((status, replayed, replay_headers["idempotent-replayed"]), (201, created, "true"))
        self.assertEqual(len(self.server.data["products"]), 7)
        headers["Idempotency-Key"] = "x" * 256
        self.assertEqual(post(good)[0], 400)

    def test_problem_details_shape(self):
        status, headers, body = urllib_call(self.server.url, {"method": "GET", "path": "/nope"})
        self.assertEqual(status, 404)
        self.assertEqual(headers["content-type"], "application/problem+json")
        self.assertEqual(set(json.loads(body)), {"type", "title", "status", "detail"})

    def test_unsupported_methods_list_allowed_ones(self):
        for method in ("POST", "PUT", "PATCH", "DELETE"):
            with self.subTest(method=method):
                status, headers, _ = urllib_call(self.server.url, {"method": method, "path": "/health"})
                self.assertEqual(status, 405)
                self.assertEqual(headers["allow"], "GET, HEAD, OPTIONS")

    def post(self, body, content_type="application/json", method="POST", path="/products"):
        case = {"method": method, "path": path, "requestBody": body,
                "requestHeaders": {"Content-Type": content_type}}
        status, headers, raw = urllib_call(self.server.url, case)
        return status, headers, json.loads(raw) if raw else None

    def test_validation_errors(self):
        valid = {"sku": "TOL-009", "name": "Pliers", "category": "tools", "priceCents": 100, "quantity": 1}
        cases = {
            "[]": "Request body must be a JSON object.",
            json.dumps(dict(valid, id=9)): "Unknown field: id.",
            json.dumps(dict(valid, sku="tol-009")): "Field sku must be three capital letters, a hyphen and three digits.",
            json.dumps(dict(valid, name=" ")): "Field name must be a non-empty string of at most 80 characters.",
            json.dumps(dict(valid, name="x" * 81)): "Field name must be a non-empty string of at most 80 characters.",
            json.dumps(dict(valid, category="food")): "Field category must be one of cables, storage, tools.",
            json.dumps(dict(valid, priceCents=-1)): "Field priceCents must be an integer from 0 to 100000000.",
            json.dumps(dict(valid, priceCents=1.5)): "Field priceCents must be an integer from 0 to 100000000.",
            json.dumps(dict(valid, quantity=True)): "Field quantity must be an integer from 0 to 100000000.",
        }
        for body, detail in cases.items():
            with self.subTest(body=body):
                status, _, payload = self.post(body)
                self.assertEqual((status, payload["detail"]), (422, detail))
        self.assertEqual(len(self.server.data["products"]), 6)

    def test_invalid_json_variants(self):
        for body in ('{"sku": "A", "sku": "B"}', '{"priceCents": NaN}', "\ufeff{}", "", "[" * 100000):
            with self.subTest(body=body[:20]):
                status, _, payload = self.post(body)
                self.assertEqual((status, payload["detail"]), (400, "Request body is not valid JSON."))

    def test_patch_media_types_and_partial_validation(self):
        status, _, payload = self.post('{"quantity": 3}', "application/json", "PATCH", "/products/2")
        self.assertEqual((status, payload["quantity"], payload["name"]), (200, 3, "HDMI cable 2 m"))
        status, _, payload = self.post('{"quantity": null}', "application/merge-patch+json", "PATCH", "/products/2")
        self.assertEqual(status, 422)
        status, _, payload = self.post('{"sku": "CBL-001"}', "application/merge-patch+json", "PATCH", "/products/2")
        self.assertEqual(status, 409)
        status, _, payload = self.post('{"quantity": 1}', "text/plain", "PATCH", "/products/2")
        self.assertEqual((status, payload["detail"]),
                         (415, "Send the body as application/merge-patch+json or application/json."))
        status, _, _ = self.post('{}', "application/json; charset=utf-8", "PATCH", "/products/2")
        self.assertEqual(status, 200)

    def test_put_and_delete_missing_product(self):
        body = json.dumps({"sku": "TOL-009", "name": "Pliers", "category": "tools", "priceCents": 1, "quantity": 1})
        self.assertEqual(self.post(body, method="PUT", path="/products/99")[0], 404)
        self.assertEqual(urllib_call(self.server.url, {"method": "DELETE", "path": "/products/99"})[0], 404)
        self.assertEqual(urllib_call(self.server.url, {"method": "OPTIONS", "path": "/products/99"})[0], 404)

    def test_ids_are_not_reused_after_delete(self):
        body = {"sku": "TOL-009", "name": "Pliers", "category": "tools", "priceCents": 1, "quantity": 1}
        status, headers, first = self.post(json.dumps(body))
        self.assertEqual((status, headers["location"], first["id"]), (201, "/products/7", 7))
        self.assertEqual(urllib_call(self.server.url, {"method": "DELETE", "path": "/products/7"})[0], 204)
        status, headers, second = self.post(json.dumps(dict(body, sku="TOL-010")))
        self.assertEqual((status, headers["location"]), (201, "/products/8"))

    def test_options_and_delete_have_no_body_or_length(self):
        for method, path in (("OPTIONS", "/health"), ("DELETE", "/products/6")):
            with self.subTest(method=method):
                status, headers, body = urllib_call(self.server.url, {"method": method, "path": path})
                self.assertEqual((status, body), (204, b""))
                self.assertNotIn("content-length", headers)
                self.assertNotIn("content-type", headers)
        self.assertEqual(headers.get("cache-control"), "no-store")

    def test_query_parameters(self):
        for query, count in (("", 6), ("?category=", 0), ("?q=CABLE", 3), ("?q=", 6),
                             ("?category=tools&q=set", 1), ("?other=1&other=2", 6)):
            with self.subTest(query=query):
                status, _, body = urllib_call(self.server.url, {"method": "GET", "path": "/products" + query})
                self.assertEqual((status, json.loads(body)["count"]), (200, count))

    def test_state_resets_on_start(self):
        self.server.data["products"].clear()
        other = api.InventoryServer(0)
        try:
            self.assertEqual(len(other.data["products"]), 6)
        finally:
            other.server_close()

    def test_head_has_no_body_but_same_length(self):
        _, get_headers, body = urllib_call(self.server.url, {"method": "GET", "path": "/products"})
        _, head_headers, head_body = urllib_call(self.server.url, {"method": "HEAD", "path": "/products"})
        self.assertEqual(head_body, b"")
        self.assertEqual(head_headers["content-length"], str(len(body)))
        self.assertEqual(get_headers["cache-control"], "no-store")


class ContractCheckTests(unittest.TestCase):
    def test_check_detects_each_drift(self):
        case = {"status": 405, "mediaType": "application/problem+json",
                "headers": {"Allow": "GET, HEAD"}, "body": {"a": 1}}
        good = (405, {"content-type": "application/problem+json", "allow": "GET, HEAD"}, b'{"a":1}')
        self.assertEqual(check(case, *good), [])
        self.assertEqual(len(check(case, 200, {"content-type": "text/html"}, b'{"a":2}')), 4)
        self.assertEqual(check(case, 405, good[1], b"not json"), ["body is not UTF-8 JSON"])

    def test_unsupported_case_version(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cases.json"
            path.write_text('{"contractVersion": "9.9.9", "cases": []}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "unsupported"):
                load_cases(path)

    def test_header_dump_parsing(self):
        headers = parse_header_dump("HTTP/1.1 405 Method Not Allowed\r\nAllow: GET, HEAD\r\nContent-Type: x\r\n\r\n")
        self.assertEqual(headers, {"allow": "GET, HEAD", "content-type": "x"})

    def test_missing_curl_fails_when_required(self):
        with patch.object(smoke.shutil, "which", return_value=None), patch("builtins.print"):
            with self.assertRaisesRegex(RuntimeError, "required"):
                smoke.run(require_curl=True)

    def test_cli_rejects_invalid_port(self):
        with self.assertRaises(SystemExit), patch("sys.stderr"):
            api.main(["--port", "70000"])


if __name__ == "__main__":
    unittest.main()
