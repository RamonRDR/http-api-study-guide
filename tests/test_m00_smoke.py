import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m00_smoke

ROOT = Path(__file__).resolve().parent.parent
LOCALES = ("en", "pt-BR", "es")
FENCE = re.compile(r"^```[a-z]*\n(.*?)^```$", re.M | re.S)


def lessons(locale):
    manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
    return [(ROOT / e["localizedPaths"][locale]).read_text(encoding="utf-8")
            for e in manifest["modules"][0]["entries"]]


def compact(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


class M00SmokeTests(unittest.TestCase):
    def test_smoke_passes(self):
        with patch("builtins.print"):
            self.assertEqual(m00_smoke.run(require_curl=False), 0)

    def test_every_published_curl_request_is_a_checked_case(self):
        commands = {case["command"] for case in m00_smoke.cases()}
        for locale in LOCALES:
            seen = set()
            for text in lessons(locale):
                for block in FENCE.findall(text):
                    for line in block.splitlines():
                        if line.startswith(("curl ", "curl.exe ")) and "--version" not in line:
                            with self.subTest(locale=locale, line=line):
                                m00_smoke.parse_command(line)
                                self.assertIn(m00_smoke.normalized(line), commands)
                                seen.add(m00_smoke.normalized(line))
            self.assertEqual(seen, commands, locale)

    def test_bodies_shown_in_lessons_match_cases(self):
        bodies = [compact(case["body"]) for case in m00_smoke.cases()
                  if case["body"] is not None and "items" not in case["body"]]
        for locale in LOCALES:
            text = "".join(lessons(locale))
            for body in bodies:
                with self.subTest(locale=locale, body=body):
                    self.assertIn(body, text)

    def test_content_lengths_shown_in_lessons_match_cases(self):
        lengths = {case["headers"]["Content-Length"] for case in m00_smoke.cases()
                   if "Content-Length" in case["headers"]}
        for locale in LOCALES:
            shown = set(re.findall(r"Content-Length: ([0-9]+)", "".join(lessons(locale))))
            self.assertTrue(shown)
            self.assertLessEqual(shown, lengths, locale)

    def test_url_breakdown_and_banner_are_published(self):
        for locale in LOCALES:
            text = "".join(lessons(locale))
            self.assertIn(m00_smoke.URL_EXAMPLE, text)
            self.assertIn(m00_smoke.LESSON_BANNER, text)
            for value in ("`127.0.0.1`", "`8080`", "`/products/1`", "`view=summary`", "`price`"):
                self.assertIn(value, text)

    def test_parse_command_rejects_unsafe_or_unknown_examples(self):
        for command in ("curl https://example.com/", "curl -X DELETE http://127.0.0.1:8080/products/1",
                        "curl -k http://127.0.0.1:8080/health", "wget http://127.0.0.1:8080/health",
                        "curl http://127.0.0.1:9090/health", "curl http://localhost:8080/health"):
            with self.subTest(command=command):
                with self.assertRaises(ValueError):
                    m00_smoke.parse_command(command)
        self.assertEqual(m00_smoke.parse_command("curl.exe -I http://127.0.0.1:8080/health"),
                         ("HEAD", "/health"))

    def test_missing_required_curl_fails(self):
        with patch("scripts.m00_smoke.shutil.which", return_value=None), patch("builtins.print"):
            with self.assertRaises(RuntimeError):
                m00_smoke.run(require_curl=True)


if __name__ == "__main__":
    unittest.main()
