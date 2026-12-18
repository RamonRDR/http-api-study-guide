import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m05_smoke
from scripts.lesson_smoke import normalized, parse_curl

ROOT = Path(__file__).resolve().parent.parent
LOCALES = ("en", "pt-BR", "es")
NAMES = ("WWW-Authenticate", "Allow", "Vary", "Retry-After", "X-RateLimit-Limit", "X-RateLimit-Remaining",
         "Access-Control-Allow-Origin", "Access-Control-Allow-Methods", "Access-Control-Allow-Headers",
         "Access-Control-Max-Age")
FENCE = re.compile(r"^```[a-z]*\n(.*?)^```$", re.M | re.S)


def entries():
    manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
    return manifest["modules"][5]["entries"]


def text(entry, locale):
    return (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")


def compact(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def key(request):
    return json.dumps(request, sort_keys=True)


class M05SmokeTests(unittest.TestCase):
    def test_smoke_passes(self):
        with patch("builtins.print"):
            self.assertEqual(m05_smoke.run(require_curl=False), 0)

    def test_lessons_follow_manifest_order(self):
        self.assertEqual([lesson for lesson, _ in m05_smoke.LESSONS], [e["id"] for e in entries()])

    def test_every_published_curl_request_is_a_checked_case(self):
        steps = dict(m05_smoke.LESSONS)
        for entry in entries():
            expected = {key(parse_curl(command, m05_smoke.FILES)) for command, _ in steps[entry["id"]]}
            for locale in LOCALES:
                seen = set()
                for block in FENCE.findall(text(entry, locale)):
                    for line in block.splitlines():
                        if line.startswith(("curl ", "curl.exe ")):
                            with self.subTest(lesson=entry["id"], locale=locale, line=line):
                                request = key(parse_curl(line, m05_smoke.FILES))
                                self.assertIn(request, expected)
                                seen.add(request)
                self.assertEqual(seen, expected, (entry["id"], locale))
            english = text(entry, "en")
            for command, _ in steps[entry["id"]]:
                self.assertIn(command, english.replace("\n", "\n"))
                self.assertEqual(normalized(command), normalized(normalized(command)))

    def test_bodies_and_lengths_shown_match_cases(self):
        steps = dict(m05_smoke.LESSONS)
        for entry in entries():
            bodies = [compact(case["body"]) for _, case in steps[entry["id"]] if case["body"] is not None]
            lengths = {str(len(body.encode("utf-8"))) for body in bodies} | {"0"}
            for case in (case for _, case in steps[entry["id"]]):
                if "Content-Length" in case["headers"]:
                    lengths.add(case["headers"]["Content-Length"])
            for locale in LOCALES:
                lesson = text(entry, locale)
                shown = set(re.findall(r"`(\{.*?\})`", lesson)) | {
                    line for block in FENCE.findall(lesson) for line in block.splitlines()
                    if line.startswith('{"') and "..." not in line}
                with self.subTest(lesson=entry["id"], locale=locale):
                    self.assertLessEqual(shown, set(bodies) | {
                        compact({"apiVersion": "0.6.0", "status": "ok"})})
                    self.assertLessEqual(set(re.findall(r"Content-Length: ([0-9]+)", lesson)), lengths)

    def test_practice_jwts_are_the_ones_the_server_signs(self):
        from scripts.practice_api_smoke import load_api
        api = load_api()
        claims = m05_smoke.CLAIMS
        self.assertEqual(m05_smoke.JWT_VALID, api.sign_jwt(claims))
        self.assertEqual(m05_smoke.JWT_EXPIRED, api.sign_jwt(dict(claims, exp=946684800)))
        valid = m05_smoke.JWT_VALID.split(".")
        self.assertEqual(m05_smoke.JWT_NONE, api.b64url(api.encode({"alg": "none", "typ": "JWT"})) + "." + valid[1] + ".")
        self.assertEqual(m05_smoke.JWT_TAMPERED,
                         valid[0] + "." + api.b64url(api.encode(dict(claims, scope="admin"))) + "." + valid[2])
        import base64
        self.assertEqual(base64.b64decode(m05_smoke.BASIC_VALUE), b"learner:practice-only")

    def test_credentials_shown_are_the_published_examples(self):
        from scripts.practice_api_smoke import load_api
        api = load_api()
        self.assertIn(m05_smoke.READER, api.BEARER_TOKENS)
        self.assertIn(m05_smoke.ADMIN, api.BEARER_TOKENS)
        self.assertIn(m05_smoke.API_KEY, api.API_KEYS)
        known = set(api.BEARER_TOKENS) | set(api.API_KEYS)
        for entry in entries():
            for locale in LOCALES:
                lesson = text(entry, locale)
                shown = set(re.findall(r"practice-(?:token|key)-[a-z0-9]+", lesson))
                with self.subTest(lesson=entry["id"], locale=locale):
                    # Only the server's published examples and the deliberately invalid ones.
                    self.assertLessEqual(shown, known | {"practice-token-unknown", "practice-key-9999",
                                                         "practice-token-readerx"})

    def test_extra_headers_shown_match_cases(self):
        steps = dict(m05_smoke.LESSONS)
        for entry in entries():
            sent = set()
            for _, case in steps[entry["id"]]:
                for name in NAMES:
                    if case["headers"].get(name) is not None:
                        sent.add(name + ": " + case["headers"][name])
            for locale in LOCALES:
                shown = set(re.findall(r"^((?:" + "|".join(NAMES) + r"): .+)$", text(entry, locale), re.M))
                with self.subTest(lesson=entry["id"], locale=locale):
                    self.assertLessEqual(shown, sent)


if __name__ == "__main__":
    unittest.main()
