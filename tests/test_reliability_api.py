import contextlib
import gzip
import http.client
import io
import json
import socket
import threading
import time
import unittest

from scripts.practice_api_smoke import load_api

api = load_api()
BODY = b'{"type":"stock.low","productId":3,"quantity":4}'


class HelperTests(unittest.TestCase):
    def test_entity_tag_lists(self):
        self.assertEqual(api.entity_tags(" * "), "*")
        self.assertEqual(api.entity_tags('"a", W/"b"'), [(False, '"a"'), (True, '"b"')])
        for malformed in ('a', '"a', 'w/"a"', '"a" "b"', '"a",', '"a b"', '*, "a"'):
            with self.subTest(malformed=malformed):
                self.assertIsNone(api.entity_tags(malformed))

    def test_if_none_match_is_weak_and_if_match_is_strong(self):
        self.assertTrue(api.none_match('W/"v1"', '"v1"'))
        self.assertTrue(api.none_match('"v0", "v1"', '"v1"'))
        self.assertFalse(api.none_match('"v0"', '"v1"'))
        self.assertFalse(api.none_match('v1', '"v1"'))
        self.assertTrue(api.if_match('"v1"', '"v1"'))
        self.assertTrue(api.if_match("*", '"v1"'))
        self.assertFalse(api.if_match('W/"v1"', '"v1"'))
        self.assertFalse(api.if_match('"v1", junk', '"v1"'))

    def test_if_modified_since_needs_a_valid_dated_value(self):
        last = api.LAST_MODIFIED
        self.assertTrue(api.not_modified_since(last, last))
        self.assertTrue(api.not_modified_since("Wed, 02 Dec 2026 09:00:00 GMT", last))
        self.assertTrue(api.not_modified_since("Tue, 01 Dec 2026 10:00:00 +0100", last))
        self.assertFalse(api.not_modified_since("Tue, 01 Dec 2026 08:59:59 GMT", last))
        for invalid in ("yesterday", "", "Tue, 01 Dec 2026 09:00:00 -0000", "Tue, 99 Dec 2026 09:00:00 GMT"):
            with self.subTest(invalid=invalid):
                self.assertFalse(api.not_modified_since(invalid, last))

    def test_gzip_acceptance(self):
        accepted = ("gzip", "GZIP", "deflate, gzip", "gzip;q=0.5", "x-gzip", "*", "identity, *;q=0.1", "br, gzip;q=1.000")
        refused = (None, "", "identity", "gzip;q=0", "gzip;q=0.000", "*;q=0", "gzip;q=0, *", "gzip;q=abc",
                   "gzip;q=1.5", "br")
        for header in accepted:
            with self.subTest(header=header):
                self.assertTrue(api.gzip_accepted(header))
        for header in refused:
            with self.subTest(header=header):
                self.assertFalse(api.gzip_accepted(header))

    def test_webhook_signature_covers_id_timestamp_and_exact_body(self):
        base = api.webhook_signature("evt_1", "100", BODY)
        self.assertRegex(base, r"^sha256=[0-9a-f]{64}$")
        self.assertNotEqual(base, api.webhook_signature("evt_2", "100", BODY))
        self.assertNotEqual(base, api.webhook_signature("evt_1", "101", BODY))
        self.assertNotEqual(base, api.webhook_signature("evt_1", "100", BODY.replace(b",", b", ")))
        self.assertNotEqual(base, api.webhook_signature("evt_1", "100", BODY, key=b"another-key"))


class ReliabilityResourceTests(unittest.TestCase):
    def setUp(self):
        self.server, self.thread = api.start_in_thread()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(10)

    def request(self, method, path, headers=None, body=None, timeout=10):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_address[1], timeout=timeout)
        try:
            connection.request(method, path, body=body, headers=headers or {})
            response = connection.getresponse()
            return response.status, {k.lower(): v for k, v in response.getheaders()}, response.read()
        finally:
            connection.close()

    def test_not_modified_has_no_body_or_length(self):
        for path, headers in (("/lab/cache/catalog", {"If-None-Match": '"catalog-v1"'}),
                              ("/lab/settings", {"If-None-Match": '"settings-v1"'})):
            with self.subTest(path=path):
                status, response_headers, body = self.request("GET", path, headers)
                self.assertEqual((status, body), (304, b""))
                self.assertNotIn("content-length", response_headers)
                self.assertNotIn("content-type", response_headers)
                self.assertIn("etag", response_headers)

    def test_compressed_report_is_valid_chunked_gzip(self):
        _, plain_headers, plain = self.request("GET", "/lab/report")
        status, headers, body = self.request("GET", "/lab/report", {"Accept-Encoding": "gzip"})
        self.assertEqual((status, headers["content-encoding"], headers["transfer-encoding"]), (200, "gzip", "chunked"))
        self.assertNotIn("content-length", headers)
        self.assertEqual(gzip.decompress(body), plain)
        self.assertLess(len(body), len(plain))
        self.assertEqual(plain_headers["vary"], headers["vary"])
        status, headers, body = self.request("HEAD", "/lab/report", {"Accept-Encoding": "gzip"})
        self.assertEqual((status, body, headers["content-encoding"]), (200, b"", "gzip"))
        # The connection stays usable after a compressed response.
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_address[1], timeout=10)
        try:
            for _ in range(2):
                connection.request("GET", "/lab/report", headers={"Accept-Encoding": "gzip"})
                response = connection.getresponse()
                self.assertEqual(gzip.decompress(response.read()), plain)
        finally:
            connection.close()

    def test_report_follows_the_current_products(self):
        self.request("DELETE", "/products/6")
        _, _, body = self.request("GET", "/lab/report")
        self.assertEqual([p["id"] for p in json.loads(body)["products"]], [1, 2, 3, 4, 5])

    def test_slow_delay_validation(self):
        cases = {"/lab/slow?delayMs=0003000": 200, "/lab/slow?delayMs=3001": 400, "/lab/slow?delayMs=-1": 400,
                 "/lab/slow?delayMs=": 400, "/lab/slow?delayMs=1&delayMs=1": 400, "/lab/slow?x=1": 400,
                 "/lab/slow?delayMs=1.5": 400}
        for path, expected in cases.items():
            if expected == 200:
                path = path.replace("0003000", "0000010")
            with self.subTest(path=path):
                self.assertEqual(self.request("GET", path)[0], expected)

    def test_slow_response_after_client_timeout_is_quiet(self):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            with self.assertRaises((TimeoutError, socket.timeout)):
                self.request("GET", "/lab/slow?delayMs=600", timeout=0.2)
            time.sleep(0.8)
        self.assertEqual(stderr.getvalue(), "")
        self.assertEqual(self.request("GET", "/lab/slow")[0], 200)

    def test_flaky_counts_every_request(self):
        statuses = [self.request(method, "/lab/flaky")[0] for method in ("HEAD", "GET", "GET", "HEAD")]
        self.assertEqual(statuses, [503, 503, 200, 200])
        self.assertEqual(json.loads(self.request("GET", "/lab/flaky")[2])["attempt"], 5)

    def test_only_one_concurrent_writer_wins_with_the_same_etag(self):
        results = []
        barrier = threading.Barrier(8)

        def put(value):
            barrier.wait()
            results.append(self.request("PUT", "/lab/settings", {"Content-Type": "application/json",
                                                                  "If-Match": '"settings-v1"'},
                                        json.dumps({"lowStockThreshold": value}))[0])

        threads = [threading.Thread(target=put, args=(value,)) for value in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(10)
        self.assertEqual(sorted(results), [200] + [412] * 7)
        _, headers, _ = self.request("GET", "/lab/settings")
        self.assertEqual(headers["etag"], '"settings-v2"')

    def test_invalid_settings_do_not_change_the_version(self):
        for body in ('{"lowStockThreshold":-1}', '{"lowStockThreshold":1001}', '{"lowStockThreshold":true}',
                     '{"lowStockThreshold":2.5}', '{"lowStockThreshold":"5"}', '[]', '{}'):
            with self.subTest(body=body):
                status = self.request("PUT", "/lab/settings", {"Content-Type": "application/json",
                                                                "If-Match": '"settings-v1"'}, body)[0]
                self.assertEqual(status, 422)
        self.assertEqual(self.request("PUT", "/lab/settings", {"Content-Type": "application/json",
                                                               "If-Match": '"settings-v1"'}, "{")[0], 400)
        _, headers, body = self.request("GET", "/lab/settings")
        self.assertEqual((headers["etag"], json.loads(body)), ('"settings-v1"', {"lowStockThreshold": 5}))

    def webhook(self, webhook_id, body=BODY, signature=None, timestamp="1798200000"):
        headers = {"Content-Type": "application/json", "Webhook-Id": webhook_id, "Webhook-Timestamp": timestamp,
                   "Webhook-Signature": signature or api.webhook_signature(webhook_id, timestamp, body)}
        status, _, raw = self.request("POST", "/lab/webhooks", headers, body)
        return status, json.loads(raw)

    def test_rejected_webhooks_are_not_remembered(self):
        bad = api.webhook_signature("evt_1", "1798200000", b"{}")
        self.assertEqual(self.webhook("evt_1", signature=bad)[0], 403)
        self.assertEqual(self.webhook("evt_1", body=b'{"type":1}')[0], 422)
        self.assertEqual(self.webhook("evt_1"), (200, {"id": "evt_1", "type": "stock.low", "duplicate": False}))
        self.assertEqual(self.webhook("evt_1")[1]["duplicate"], True)
        self.assertEqual(self.webhook("evt_2")[1]["duplicate"], False)

    def test_webhook_header_formats(self):
        for webhook_id, timestamp in (("", "1"), ("a" * 65, "1"), ("evt 1", "1"), ("evt_1", ""), ("evt_1", "-1"),
                                      ("evt_1", "1" * 13)):
            with self.subTest(webhook_id=webhook_id, timestamp=timestamp):
                signature = "sha256=" + "0" * 64
                self.assertEqual(self.webhook(webhook_id, signature=signature, timestamp=timestamp)[0], 400)

    def trace(self, headers=None, query=""):
        status, response_headers, raw = self.request("GET", "/lab/trace" + query, headers)
        body = json.loads(raw)
        self.assertEqual((status, response_headers["x-request-id"]), (200, body["requestId"]))
        return body

    def test_trace_ids_and_redaction(self):
        self.assertEqual(self.trace({"X-Request-ID": "a" * 64})["requestId"], "a" * 64)
        self.assertEqual(self.trace({"X-Request-ID": "  order.7:retry-1  "})["requestId"], "order.7:retry-1")
        self.assertEqual(self.trace({"X-Request-ID": "a" * 65})["requestId"], "req-000001")
        self.assertEqual(self.trace({"X-Request-ID": "é"})["requestId"], "req-000002")
        body = self.trace({"Authorization": "Bearer practice-token-reader"},
                          "?Token=a&API_KEY=b&secret=c&view=1&view=2&access_token=d")
        self.assertEqual(body["log"]["query"], {"Token": "[redacted]", "API_KEY": "[redacted]",
                                                "secret": "[redacted]", "view": "1", "access_token": "[redacted]"})
        self.assertEqual(body["log"]["authorization"], "Bearer [redacted]")
        self.assertNotIn("practice-token-reader", json.dumps(body))
        status, headers, raw = self.request("HEAD", "/lab/trace")
        self.assertEqual((status, raw, headers["x-request-id"]), (200, b"", "req-000004"))

    def test_access_log_redacts_sensitive_query_parameters(self):
        self.server.verbose = True
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            self.request("GET", "/lab/trace?token=practice-token-reader&view=summary&API%5FKEY=k1&password",
                         {"Authorization": "Bearer practice-token-admin"})
            self.request("GET", "/products?access_token=t2&limit=2")
            self.request("GET", "/health")
        log = stderr.getvalue()
        for secret in ("practice-token-reader", "practice-token-admin", "k1", "t2"):
            self.assertNotIn(secret, log)
        self.assertIn('"GET /lab/trace?token=[redacted]&view=summary&API%5FKEY=[redacted]&password=[redacted] HTTP/1.1" 200',
                      log)
        self.assertIn('"GET /products?access_token=[redacted]&limit=2 HTTP/1.1" 200', log)
        self.assertIn('"GET /health HTTP/1.1" 200', log)

    def test_redact_target_keeps_other_parts(self):
        self.assertEqual(api.redact_target("/a"), "/a")
        self.assertEqual(api.redact_target("/a?"), "/a?")
        self.assertEqual(api.redact_target("/a?Secret=1&x=&&y"), "/a?Secret=[redacted]&x=&&y")

    def test_methods_and_options(self):
        for path, allow in api.RELIABILITY.items():
            with self.subTest(path=path):
                status, headers, _ = self.request("OPTIONS", path)
                self.assertEqual((status, headers["allow"]), (204, ", ".join(allow)))
                self.assertEqual(self.request("PATCH", path, {"Content-Type": "application/json"}, "{}")[0], 405)


if __name__ == "__main__":
    unittest.main()
