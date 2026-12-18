import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m01_smoke
from scripts.lesson_smoke import normalized, parse_curl

ROOT = Path(__file__).resolve().parent.parent
LOCALES = ("en", "pt-BR", "es")
FENCE = re.compile(r"^```[a-z]*\n(.*?)^```$", re.M | re.S)


def entries():
    manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
    return manifest["modules"][1]["entries"]


def text(entry, locale):
    return (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")


def compact(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def key(request):
    return json.dumps(request, sort_keys=True)


class M01SmokeTests(unittest.TestCase):
    def test_smoke_passes(self):
        with patch("builtins.print"):
            self.assertEqual(m01_smoke.run(require_curl=False), 0)

    def test_lessons_follow_manifest_order(self):
        self.assertEqual([lesson for lesson, _ in m01_smoke.LESSONS], [e["id"] for e in entries()])

    def test_every_published_curl_request_is_a_checked_case(self):
        steps = dict(m01_smoke.LESSONS)
        for entry in entries():
            expected = {key(parse_curl(command, m01_smoke.FILES)) for command, _ in steps[entry["id"]]}
            for locale in LOCALES:
                seen = set()
                for block in FENCE.findall(text(entry, locale)):
                    for line in block.splitlines():
                        if line.startswith(("curl ", "curl.exe ")):
                            with self.subTest(lesson=entry["id"], locale=locale, line=line):
                                request = key(parse_curl(line, m01_smoke.FILES))
                                self.assertIn(request, expected)
                                seen.add(request)
                self.assertEqual(seen, expected, (entry["id"], locale))
            english = text(entry, "en")
            for command, _ in steps[entry["id"]]:
                self.assertIn(command, english.replace("\n", "\n"))
                self.assertEqual(normalized(command), normalized(normalized(command)))

    def test_bodies_and_lengths_shown_match_cases(self):
        steps = dict(m01_smoke.LESSONS)
        for entry in entries():
            bodies = [compact(case["body"]) for _, case in steps[entry["id"]] if case["body"] is not None]
            lengths = {str(len(body.encode("utf-8"))) for body in bodies} | {"36", str(len(m01_smoke.NEW_PRODUCT))}
            for case in (case for _, case in steps[entry["id"]]):
                if "Content-Length" in case["headers"]:
                    lengths.add(case["headers"]["Content-Length"])
            for locale in LOCALES:
                lesson = text(entry, locale)
                shown = set(re.findall(r"`(\{.*?\})`", lesson)) | {
                    line for block in FENCE.findall(lesson) for line in block.splitlines()
                    if line.startswith('{"') and "..." not in line}
                with self.subTest(lesson=entry["id"], locale=locale):
                    self.assertLessEqual(shown - {m01_smoke.NEW_PRODUCT}, set(bodies) | {
                        compact({"apiVersion": "0.7.0", "status": "ok"})})
                    self.assertLessEqual(set(re.findall(r"Content-Length: ([0-9]+)", lesson)), lengths)

    def test_parser_rejects_unreviewed_options_and_hosts(self):
        for command in ("curl -k http://127.0.0.1:8080/health", "curl https://example.com/",
                        "curl --user user:secret http://127.0.0.1:8080/health",
                        "curl --data-binary @other.json http://127.0.0.1:8080/products",
                        "curl -d @product.json http://127.0.0.1:8080/products",
                        "curl -F upload=@other.txt;type=text/plain http://127.0.0.1:8080/lab/echo",
                        "curl -F upload=@product.json http://127.0.0.1:8080/lab/echo",
                        "curl -F a=b -d c=d http://127.0.0.1:8080/lab/echo",
                        "curl -G -d q=x http://127.0.0.1:8080/products",
                        "curl -X", "curl http://127.0.0.1:8080/a http://127.0.0.1:8080/b"):
            with self.subTest(command=command):
                with self.assertRaises(ValueError):
                    parse_curl(command, m01_smoke.FILES)

    def test_windows_file_variant_matches_bash_post(self):
        windows = parse_curl('curl.exe -i -H "Content-Type: application/json" --data-binary "@product.json"'
                             " http://127.0.0.1:8080/products", m01_smoke.FILES)
        self.assertEqual(windows, parse_curl(m01_smoke.POST_CMD, m01_smoke.FILES))
        self.assertEqual(windows["method"], "POST")


if __name__ == "__main__":
    unittest.main()
