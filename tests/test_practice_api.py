import json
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
