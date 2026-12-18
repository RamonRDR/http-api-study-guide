import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m06_smoke
from scripts.lesson_smoke import normalized, parse_curl

ROOT = Path(__file__).resolve().parent.parent
LOCALES = ("en", "pt-BR", "es")
NAMES = ("Cache-Control", "ETag", "Last-Modified", "Vary", "Content-Encoding", "Transfer-Encoding", "Retry-After",
         "X-Request-ID", "Allow")
FENCE = re.compile(r"^```[a-z]*\n(.*?)^```$", re.M | re.S)


def entries():
    manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
    return manifest["modules"][6]["entries"]


def text(entry, locale):
    return (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")


def compact(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def key(request):
    return json.dumps(request, sort_keys=True)


class M06SmokeTests(unittest.TestCase):
    def test_smoke_passes(self):
        with patch("builtins.print"):
            self.assertEqual(m06_smoke.run(require_curl=False), 0)

    def test_lessons_follow_manifest_order(self):
        self.assertEqual([lesson for lesson, _ in m06_smoke.LESSONS], [e["id"] for e in entries()])

    def test_every_published_curl_request_is_a_checked_case(self):
        steps = dict(m06_smoke.LESSONS)
        for entry in entries():
            expected = {key(parse_curl(command, m06_smoke.FILES)) for command, _ in steps[entry["id"]]}
            for locale in LOCALES:
                seen = set()
                for block in FENCE.findall(text(entry, locale)):
                    for line in block.splitlines():
                        if line.startswith(("curl ", "curl.exe ")):
                            with self.subTest(lesson=entry["id"], locale=locale, line=line):
                                request = key(parse_curl(line, m06_smoke.FILES))
                                self.assertIn(request, expected)
                                seen.add(request)
                self.assertEqual(seen, expected, (entry["id"], locale))
            english = text(entry, "en")
            for command, _ in steps[entry["id"]]:
                self.assertIn(command, english.replace("\n", "\n"))
                self.assertEqual(normalized(command), normalized(normalized(command)))

    def test_bodies_and_lengths_shown_match_cases(self):
        steps = dict(m06_smoke.LESSONS)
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
                    self.assertLessEqual(shown, set(bodies))
                    self.assertLessEqual(set(re.findall(r"Content-Length: ([0-9]+)", lesson)), lengths)

    def test_webhook_signature_and_secret_are_the_servers(self):
        from scripts.practice_api_smoke import load_api
        api = load_api()
        self.assertEqual(m06_smoke.WEBHOOK_SIGNATURE, api.webhook_signature(
            m06_smoke.WEBHOOK_ID, m06_smoke.WEBHOOK_TIMESTAMP, m06_smoke.WEBHOOK_BODY.encode("utf-8")))
        self.assertNotEqual(m06_smoke.WEBHOOK_SIGNATURE, api.webhook_signature(
            m06_smoke.WEBHOOK_ID, m06_smoke.WEBHOOK_TIMESTAMP, m06_smoke.TAMPERED_BODY.encode("utf-8")))
        for entry in entries():
            for locale in LOCALES:
                for secret in re.findall(r"practice-webhook-[a-z]+", text(entry, locale)):
                    self.assertEqual(secret.encode("ascii"), api.WEBHOOK_SECRET)

    def test_credentials_shown_are_the_published_examples(self):
        from scripts.practice_api_smoke import load_api
        api = load_api()
        self.assertIn(m06_smoke.READER, api.BEARER_TOKENS)
        for entry in entries():
            for locale in LOCALES:
                shown = set(re.findall(r"practice-(?:token|key)-[a-z0-9]+", text(entry, locale)))
                with self.subTest(lesson=entry["id"], locale=locale):
                    self.assertLessEqual(shown, set(api.BEARER_TOKENS) | set(api.API_KEYS))

    def test_status_lines_shown_match_cases(self):
        steps = dict(m06_smoke.LESSONS)
        for entry in entries():
            statuses = {str(case["status"]) for _, case in steps[entry["id"]]}
            for locale in LOCALES:
                lesson = text(entry, locale)
                with self.subTest(lesson=entry["id"], locale=locale):
                    self.assertLessEqual(set(re.findall(r"^HTTP/1\.1 ([0-9]{3}) ", lesson, re.M)), statuses)
                    for block in FENCE.findall(lesson):
                        if block.startswith("HTTP/1.1 304 "):
                            self.assertNotIn("Content-Length", block)
                            self.assertNotIn("Content-Type", block)

    def test_timeouts_are_checked_and_shown(self):
        steps = dict(m06_smoke.LESSONS)["m06.timeouts"]
        timed_out = [command for command, case in steps if case["status"] == 0]
        self.assertEqual(len(timed_out), 1)
        self.assertEqual(parse_curl(timed_out[0])["maxTime"], 1)
        for locale in LOCALES:
            self.assertIn("curl: (28) Operation timed out", text(entries()[4], locale))

    def test_extra_headers_shown_match_cases(self):
        steps = dict(m06_smoke.LESSONS)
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
