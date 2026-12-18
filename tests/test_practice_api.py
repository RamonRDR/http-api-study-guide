import http.client
import json
import socket
import unittest
from unittest.mock import patch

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

    def test_binds_loopback_only(self):
        self.assertEqual(self.server.server_address[0], "127.0.0.1")
        self.assertTrue(self.server.url.startswith("http://127.0.0.1:"))

    def test_contract_cases_pass_with_urllib(self):
        for case in load_cases():
            with self.subTest(case=case["name"]):
                self.assertEqual(check(case, *urllib_call(self.server.url, case)), [])

    def test_contract_cases_cover_success_and_errors(self):
        statuses = sorted({case["status"] for case in load_cases()})
        self.assertEqual(statuses, [200, 404, 405])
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
            self.assertEqual(response.getheader("Server"), "InventoryPracticeAPI/0.1.0")
            self.assertIn(b"Server: InventoryPracticeAPI/0.1.0\r\n",
                          self.raw_exchange(b"GET /health HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n"))
        finally:
            connection.close()

    def test_small_body_is_drained_and_connection_reused(self):
        connection = http.client.HTTPConnection(*self.server.server_address[:2], timeout=10)
        try:
            connection.request("POST", "/products", body=b"x" * 70000)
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
            "oversized": b"POST /products HTTP/1.1\r\nHost: x\r\nContent-Length: " + oversized
                         + b"\r\n\r\nxGET",
            "chunked": b"POST /products HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked"
                       b"\r\n\r\n4\r\nxGET\r\n0\r\n\r\n",
            "invalid-length": b"POST /products HTTP/1.1\r\nHost: x\r\nContent-Length: 1x\r\n\r\nx",
            "duplicate-length": b"POST /products HTTP/1.1\r\nHost: x\r\nContent-Length: 1"
                                b"\r\nContent-Length: 1\r\n\r\nx",
        }
        for name, request in requests.items():
            with self.subTest(case=name):
                data = self.raw_exchange(request + follow)
                self.assertTrue(data.startswith(b"HTTP/1.1 405 "), data[:40])
                self.assertIn(b"\r\nConnection: close\r\n", data)
                self.assertEqual(data.count(b"HTTP/1.1 "), 1, data)
        # A body cut short by the client end closes the connection too.
        data = self.raw_exchange(b"POST /products HTTP/1.1\r\nHost: x\r\nContent-Length: 10\r\n\r\nxx")
        self.assertTrue(data.startswith(b"HTTP/1.1 405 "))
        self.assertIn(b"\r\nConnection: close\r\n", data)

    def test_problem_details_shape(self):
        status, headers, body = urllib_call(self.server.url, {"method": "GET", "path": "/nope"})
        self.assertEqual(status, 404)
        self.assertEqual(headers["content-type"], "application/problem+json")
        self.assertEqual(set(json.loads(body)), {"type", "title", "status", "detail"})

    def test_every_method_is_answered(self):
        for method in ("POST", "PUT", "PATCH", "DELETE", "OPTIONS"):
            with self.subTest(method=method):
                status, headers, _ = urllib_call(self.server.url, {"method": method, "path": "/health"})
                self.assertEqual(status, 405)
                self.assertEqual(headers["allow"], "GET, HEAD")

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
