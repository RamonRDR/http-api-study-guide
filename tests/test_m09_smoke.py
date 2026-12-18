import copy
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m09_smoke
from scripts.lesson_smoke import normalized, parse_curl
from scripts.reference import CATALOG

ROOT = Path(__file__).resolve().parent.parent


class M09SmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((ROOT / CATALOG).read_text(encoding="utf-8"))
        cls.cases = m09_smoke.known_cases()

    def test_smoke_passes(self):
        with patch("builtins.print"):
            self.assertEqual(m09_smoke.run(), 0)

    def test_every_example_is_planned_from_a_lesson_case(self):
        steps, problems = m09_smoke.plan(self.catalog, self.cases)
        self.assertEqual(problems, [])
        examples = list(m09_smoke.examples(self.catalog))
        self.assertEqual(len(steps), len(examples))
        for (label, ((command, expected),)), (cid, name, original, status) in zip(steps, examples):
            self.assertTrue(label.startswith("%s %s (as m0" % (cid, name)), label)
            self.assertEqual(command, original)
            self.assertEqual(expected["status"], status)
            parse_curl(command, m09_smoke.example_files(self.catalog)[0])

    def test_unknown_command_or_status_is_reported(self):
        for command, status in (("curl -i http://127.0.0.1:8080/products/1", 404),
                                ("curl -i http://127.0.0.1:8080/products/12", 200),
                                ("curl -I http://127.0.0.1:8080/products/1", 200)):
            catalog = copy.deepcopy(self.catalog)
            catalog["categories"][0]["entries"][0]["example"] = {"command": command, "status": status}
            with self.subTest(command=command, status=status):
                steps, problems = m09_smoke.plan(catalog, self.cases)
                self.assertEqual(len(problems), 1)
                self.assertIn(command, problems[0])
                self.assertEqual(len(steps), len(list(m09_smoke.examples(self.catalog))) - 1)

    def test_quoting_differences_still_match(self):
        catalog = copy.deepcopy(self.catalog)
        catalog["categories"][0]["entries"][0]["example"] = {
            "command": 'curl -i "http://127.0.0.1:8080/products/1"', "status": 200}
        steps, problems = m09_smoke.plan(catalog, self.cases)
        self.assertEqual(problems, [])
        self.assertEqual(normalized(steps[0][1][0][0]), "curl -i http://127.0.0.1:8080/products/1")

    def test_failures_from_unknown_examples_fail_the_run(self):
        catalog = copy.deepcopy(self.catalog)
        for category in catalog["categories"]:
            for item in category["entries"]:
                item.pop("example", None)
        catalog["categories"][0]["entries"][0]["example"] = {
            "command": "curl -i http://127.0.0.1:8080/products/1", "status": 500}
        text = json.dumps(catalog)
        with patch("builtins.print"), patch.object(Path, "read_text", return_value=text):
            self.assertEqual(m09_smoke.run(), 1)

    def test_sources_cover_every_lesson_module_and_the_projects(self):
        self.assertEqual([label for label, _ in m09_smoke.SOURCES],
                         ["M01", "M02", "M03", "M04", "M05", "M06", "M07", "M08"])
        self.assertFalse(hasattr(m09_smoke, "FILES"))

    def test_uploaded_files_come_only_from_the_catalog(self):
        files, problems = m09_smoke.example_files(self.catalog)
        self.assertEqual((files, problems), ({"notes.txt": "Cable test notes\n"}, []))
        uploads = [i for c in self.catalog["categories"] for i in c["entries"]
                   if "@" in i.get("example", {}).get("command", "")]
        self.assertEqual(len(uploads), 2)
        for item in uploads:
            self.assertEqual(item["example"]["files"], files)
        conflicting = copy.deepcopy(self.catalog)
        [i for c in conflicting["categories"] for i in c["entries"]
         if "@" in i.get("example", {}).get("command", "")][1]["example"]["files"]["notes.txt"] = "Other\n"
        self.assertEqual(len(m09_smoke.example_files(conflicting)[1]), 1)

    def test_upload_with_other_file_text_fails_the_run(self):
        catalog = copy.deepcopy(self.catalog)
        for category in catalog["categories"]:
            category["entries"] = [i for i in category["entries"] if "@" in i.get("example", {}).get("command", "")]
            for item in category["entries"]:
                item["example"]["files"] = {"notes.txt": "Other notes\n"}
        text = json.dumps(catalog)
        with patch("builtins.print"), patch.object(Path, "read_text", return_value=text):
            self.assertEqual(m09_smoke.run(), 4)


if __name__ == "__main__":
    unittest.main()
