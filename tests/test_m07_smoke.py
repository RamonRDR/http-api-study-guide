import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m07_smoke
from scripts.lesson_smoke import normalized, parse_curl

ROOT = Path(__file__).resolve().parent.parent
LOCALES = ("en", "pt-BR", "es")
FENCE = re.compile(r"^```([a-z]*)\n(.*?)^```$", re.M | re.S)
CHECKER = "python practice-api/contract_check.py"


def entries():
    manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
    return manifest["modules"][7]["entries"]


def text(entry, locale):
    return (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")


def fences(entry, locale, kind=None):
    return [body for lang, body in FENCE.findall(text(entry, locale)) if kind is None or lang == kind]


def compact(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def key(request):
    return json.dumps(request, sort_keys=True)


class M07SmokeTests(unittest.TestCase):
    def test_smoke_passes(self):
        with patch("builtins.print"):
            self.assertEqual(m07_smoke.run(require_curl=False), 0)

    def test_lessons_follow_manifest_order(self):
        self.assertEqual([lesson for lesson, _ in m07_smoke.LESSONS], [e["id"] for e in entries()])
        self.assertTrue(all(e["status"] == "published" for e in entries()))

    def test_every_published_curl_request_is_a_checked_case(self):
        steps = dict(m07_smoke.LESSONS)
        for entry in entries():
            expected = {key(parse_curl(command, m07_smoke.FILES)) for command, _ in steps[entry["id"]]}
            for locale in LOCALES:
                seen = set()
                for block in fences(entry, locale):
                    for line in block.splitlines():
                        if line.startswith(("curl ", "curl.exe ")):
                            with self.subTest(lesson=entry["id"], locale=locale, line=line):
                                request = key(parse_curl(line, m07_smoke.FILES))
                                self.assertIn(request, expected)
                                seen.add(request)
                self.assertEqual(seen, expected, (entry["id"], locale))
            for command, _ in steps[entry["id"]]:
                self.assertIn(command, text(entry, "en"))
                self.assertEqual(normalized(command), normalized(normalized(command)))

    def test_python_client_shown_is_the_one_executed(self):
        for entry in entries():
            for locale in LOCALES:
                with self.subTest(lesson=entry["id"], locale=locale):
                    shown = fences(entry, locale, "python")
                    if entry["id"] == "m07.python-urllib":
                        self.assertEqual(shown, [m07_smoke.CLIENT])
                        self.assertIn(m07_smoke.CLIENT_OUTPUT, fences(entry, locale, "text"))
                    else:
                        self.assertEqual(shown, [])

    def test_checker_runs_shown_are_the_ones_executed(self):
        outputs = {"python practice-api/contract_check.py": m07_smoke.CONTRACT_OUTPUT,
                   "python practice-api/contract_check.py --contract settings-openapi.json":
                       m07_smoke.SETTINGS_OUTPUT,
                   "python practice-api/contract_check.py --contract drifted.json": m07_smoke.DRIFTED_OUTPUT}
        known_outputs = set(outputs.values()) | {m07_smoke.CLIENT_OUTPUT}
        for entry in entries():
            for locale in LOCALES:
                commands = [line for block in fences(entry, locale, "bash") for line in block.splitlines()
                            if line.startswith("python ")]
                texts = fences(entry, locale, "text")
                with self.subTest(lesson=entry["id"], locale=locale):
                    for command in commands:
                        if command.startswith(CHECKER):
                            self.assertIn(command, outputs)
                            self.assertIn(outputs[command], texts)
                    for block in texts:
                        if block.startswith(("PASS ", "FAIL ", "SKIP ")):
                            self.assertIn(block, known_outputs)

    def test_json_shown_is_the_contract(self):
        excerpt = json.dumps(m07_smoke.OPENAPI["paths"]["/products/{id}"]["get"], indent=2, ensure_ascii=False)
        settings = json.dumps(m07_smoke.SETTINGS_CONTRACT, indent=2, ensure_ascii=False)
        wanted = {"m07.openapi-reading": [excerpt + "\n"], "m07.openapi-writing": [settings + "\n"]}
        for entry in entries():
            for locale in LOCALES:
                with self.subTest(lesson=entry["id"], locale=locale):
                    self.assertEqual(fences(entry, locale, "json"), wanted.get(entry["id"], []))

    def test_powershell_urls_are_checked_paths(self):
        steps = dict(m07_smoke.LESSONS)
        for entry in entries():
            paths = {parse_curl(command, m07_smoke.FILES)["path"] for command, _ in steps[entry["id"]]}
            for locale in LOCALES:
                for block in fences(entry, locale, "powershell"):
                    for path in re.findall(r"http://127\.0\.0\.1:8080(/[^\s'\"]*)", block):
                        with self.subTest(lesson=entry["id"], locale=locale, path=path):
                            self.assertIn(path, paths)

    def test_bodies_and_lengths_shown_match_cases(self):
        steps = dict(m07_smoke.LESSONS)
        for entry in entries():
            bodies = {compact(case["body"]) for _, case in steps[entry["id"]] if case["body"] is not None}
            lengths = {str(len(body.encode("utf-8"))) for body in bodies} | {"0"}
            for locale in LOCALES:
                lesson = text(entry, locale)
                shown = set(re.findall(r"`(\{.*?\})`", lesson)) | {
                    line for block in fences(entry, locale) for line in block.splitlines()
                    if line.startswith('{"') and "..." not in line}
                with self.subTest(lesson=entry["id"], locale=locale):
                    self.assertLessEqual(shown, bodies)
                    self.assertLessEqual(set(re.findall(r"Content-Length: ([0-9]+)", lesson)), lengths)


if __name__ == "__main__":
    unittest.main()
