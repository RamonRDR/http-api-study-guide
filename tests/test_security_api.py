import base64
import http.client
import json
import unittest

from scripts.practice_api_smoke import load_api, urllib_call

api = load_api()
CLAIMS = {"iss": "practice-api", "aud": "inventory", "sub": "learner", "scope": "read", "exp": 4102444800}


def basic(text):
    return "Basic " + base64.b64encode(text.encode("utf-8")).decode("ascii")


class SecurityResourceTests(unittest.TestCase):
    def setUp(self):
        self.server, self.thread = api.start_in_thread()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(10)

    def call(self, path, headers=None, method="GET"):
        status, response_headers, raw = urllib_call(self.server.url, {
            "method": method, "path": path, "requestHeaders": headers or {}})
        return status, response_headers, json.loads(raw) if raw else None

    def raw_call(self, path, header_lines):
        """Send headers exactly, including repeated ones that urllib would merge."""
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_address[1], timeout=10)
        try:
            connection.putrequest("GET", path, skip_accept_encoding=True)
            for name, value in header_lines:
                connection.putheader(name, value)
            connection.endheaders()
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def test_basic_credentials_are_checked_exactly(self):
        cases = {basic("learner:practice-only"): 200, basic("learner:Practice-only"): 401,
                 basic("Learner:practice-only"): 401, basic("learner"): 401, basic("learner:"): 401,
                 "Basic !!!": 401, "Basic": 401, "basic " + basic("learner:practice-only")[6:]: 200,
                 "Basic " + base64.b64encode(b"learner:practice-only").decode().rstrip("="): 200,
                 "Basic " + base64.b64encode(b"\xff\xfe:x").decode(): 401}
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(self.call("/lab/whoami", {"Authorization": value})[0], expected)

    def test_unknown_scheme_gets_both_challenges(self):
        status, headers, payload = self.call("/lab/whoami", {"Authorization": "Digest x"})
        self.assertEqual(status, 401)
        self.assertEqual(headers["www-authenticate"], 'Basic realm="practice-api", Bearer realm="practice-api"')
        self.assertIn("X-API-Key", payload["detail"])

    def test_repeated_credentials_are_refused(self):
        lines = [("Authorization", "Bearer practice-token-reader"), ("Authorization", "Bearer practice-token-admin")]
        self.assertEqual(self.raw_call("/lab/admin", lines)[0], 400)
        lines = [("X-API-Key", "practice-key-0001"), ("X-API-Key", "practice-key-0001")]
        self.assertEqual(self.raw_call("/lab/whoami", lines)[0], 400)

    def test_authorization_is_separate_from_authentication(self):
        expected = {"practice-token-reader": 403, "practice-token-admin": 200}
        for token, status in expected.items():
            with self.subTest(token=token):
                self.assertEqual(self.call("/lab/admin", {"Authorization": "Bearer " + token})[0], status)
        status, headers, _ = self.call("/lab/admin", {"Authorization": basic("learner:practice-only")})
        self.assertEqual(status, 403)
        self.assertNotIn("www-authenticate", headers)

    def test_head_options_and_negotiation(self):
        status, headers, payload = self.call("/lab/whoami", {"X-API-Key": "practice-key-0001"}, "HEAD")
        self.assertEqual((status, payload), (200, None))
        self.assertEqual(headers["content-type"], "application/json")
        status, headers, payload = self.call("/lab/admin", method="OPTIONS")
        self.assertEqual((status, headers["allow"], payload), (204, "GET, HEAD, OPTIONS", None))
        status, _, payload = self.call("/lab/whoami", {"X-API-Key": "practice-key-0001", "Accept": "text/html"})
        self.assertEqual(status, 406)
        for method in ("POST", "PUT", "PATCH", "DELETE"):
            with self.subTest(method=method):
                self.assertEqual(self.call("/lab/jwt", method=method)[0], 405)

    def test_existing_resources_need_no_credentials(self):
        self.assertEqual(self.call("/products/1")[0], 200)
        self.assertEqual(self.call("/health")[0], 200)

    def test_jwt_rules(self):
        now = 2000000000
        good = api.sign_jwt(CLAIMS)
        self.assertEqual(api.verify_jwt(good, now), CLAIMS)
        bad = {
            "wrong issuer": api.sign_jwt(dict(CLAIMS, iss="someone-else")),
            "wrong audience": api.sign_jwt(dict(CLAIMS, aud="billing")),
            "exp as text": api.sign_jwt(dict(CLAIMS, exp="4102444800")),
            "exp as boolean": api.sign_jwt(dict(CLAIMS, exp=True)),
            "exp equal to now": api.sign_jwt(dict(CLAIMS, exp=now)),
            "no exp": api.sign_jwt({k: v for k, v in CLAIMS.items() if k != "exp"}),
            "other key": api.sign_jwt(CLAIMS, key=b"another-key"),
            "HS512 header": api.sign_jwt(CLAIMS, header={"alg": "HS512", "typ": "JWT"}),
            "two parts": ".".join(good.split(".")[:2]),
            "padding": good + "==",
            "payload not JSON": good.split(".")[0] + "." + api.b64url(b"not json") + "." + good.split(".")[2],
            "payload is a list": api.sign_jwt(["iss"]),
            "duplicate claim": good.split(".")[0] + "." + api.b64url(b'{"exp":1,"exp":4102444800}') + ".x",
            "deep nesting": api.b64url(b"[" * 5000 + b"]" * 5000) + "." + good.split(".")[1] + ".x",
        }
        for label, token in bad.items():
            with self.subTest(label=label):
                with self.assertRaises(api.ApiError) as raised:
                    api.verify_jwt(token, now)
                self.assertEqual(raised.exception.status, 401)

    def test_jwt_endpoint_requires_bearer(self):
        for value in ("Basic abc", "Bearer", "Bearer   "):
            with self.subTest(value=value):
                status, headers, _ = self.call("/lab/jwt", {"Authorization": value})
                self.assertEqual((status, headers["www-authenticate"]), (401, 'Bearer realm="practice-api"'))

    def test_cors_answers_only_the_allowed_origin(self):
        origin = {"Origin": "http://localhost:3000"}
        for other in ("http://LOCALHOST:3000", "http://localhost:3000/", "null", "http://localhost"):
            with self.subTest(origin=other):
                _, headers, _ = self.call("/lab/cors", {"Origin": other})
                self.assertNotIn("access-control-allow-origin", headers)
                self.assertEqual(headers["vary"], "Origin")
        refused = [{"Access-Control-Request-Method": "GET", "Access-Control-Request-Headers": "x-debug"},
                   {"Access-Control-Request-Method": "POST"}, {}]
        for extra in refused:
            with self.subTest(extra=extra):
                _, headers, _ = self.call("/lab/cors", dict(origin, **extra), "OPTIONS")
                self.assertNotIn("access-control-allow-origin", headers)
        _, headers, _ = self.call("/lab/cors", dict(origin, **{"Access-Control-Request-Method": "GET"}), "OPTIONS")
        self.assertEqual(headers["access-control-allow-origin"], "http://localhost:3000")
        _, headers, _ = self.call("/lab/whoami", dict(origin, **{"X-API-Key": "practice-key-0001"}))
        self.assertNotIn("access-control-allow-origin", headers)

    def test_rate_limit_blocks_then_recovers(self):
        now = [1000.0]
        self.server.clock = lambda: now[0]
        for remaining in (2, 1, 0):
            self.assertEqual(self.call("/lab/limited")[2]["remaining"], remaining)
        status, headers, _ = self.call("/lab/limited")
        self.assertEqual((status, headers["retry-after"]), (429, "60"))
        now[0] += 45.5
        status, headers, _ = self.call("/lab/limited")
        self.assertEqual((status, headers["retry-after"]), (429, "15"))
        now[0] += 14.5
        status, headers, payload = self.call("/lab/limited")
        self.assertEqual((status, payload["remaining"], headers["x-ratelimit-remaining"]), (200, 2, "2"))

    def test_rate_limit_retry_after_never_exceeds_the_block_with_fractional_clocks(self):
        for start in (4.01, 1023.9999999999999, 0.1, 7.3):
            with self.subTest(start=start):
                now = [start]
                self.server.clock = lambda: now[0]
                self.server.used, self.server.blocked_until = 0, None
                for _ in range(3):
                    self.call("/lab/limited")
                self.assertEqual(self.call("/lab/limited")[1]["retry-after"], "60")
                now[0] += 1e-9
                self.assertEqual(self.call("/lab/limited")[1]["retry-after"], "60")
                now[0] += 59.5
                self.assertEqual(self.call("/lab/limited")[1]["retry-after"], "1")

    def test_rate_limit_counts_head_and_ignores_other_resources(self):
        self.call("/lab/limited", method="HEAD")
        self.call("/products")
        self.assertEqual(self.call("/lab/limited")[2]["remaining"], 1)


if __name__ == "__main__":
    unittest.main()
