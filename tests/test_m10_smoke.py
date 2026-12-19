import copy
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m10_smoke
from scripts.assessments import RECORDS
from scripts.lesson_smoke import parse_curl
from scripts.m09_smoke import known_cases

ROOT = Path(__file__).resolve().parent.parent


class M10SmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = json.loads((ROOT / RECORDS).read_text(encoding="utf-8"))
        cls.cases = known_cases()

    def test_smoke_passes(self):
        with patch("builtins.print"):
            self.assertEqual(m10_smoke.run(), 0)

    def test_every_command_is_planned_from_a_lesson_case(self):
        steps, files, problems = m10_smoke.plan(self.records, self.cases)
        self.assertEqual(problems, [])
        commands = list(m10_smoke.commands(self.records))
        self.assertEqual(len(commands), 56)            # 24 quiz, 12 challenge, 17 question and 3 mock commands
        self.assertEqual(sum(1 for c in commands if c[0].startswith("challenge-")), 12)
        self.assertEqual(sum(1 for c in commands if c[0].startswith("question-")), 17)
        self.assertEqual([c[0] for c in commands if c[0].startswith("mock-")],
                         ["mock-junior-01 part 3", "mock-mid-01 part 3", "mock-senior-01 part 3"])
        self.assertEqual(len(steps), len(commands))
        for (label, ((command, expected),)), (rid, original, status, _) in zip(steps, commands):
            self.assertTrue(label.startswith(rid + " (as m0"), label)
            self.assertEqual(command, original)
            self.assertEqual(expected["status"], status)
            parse_curl(command, files)

    def test_unknown_command_or_status_is_reported(self):
        for command, status in (("curl -i http://127.0.0.1:8080/products/1", 404),
                                ("curl -i http://127.0.0.1:8080/products/12", 200)):
            records = copy.deepcopy(self.records)
            records["challenges"]["junior"][0]["solution"] = {"command": command, "status": status}
            with self.subTest(command=command):
                steps, _, problems = m10_smoke.plan(records, self.cases)
                self.assertEqual(len(problems), 1)
                self.assertIn("challenge-junior-01", problems[0])
                self.assertEqual(len(steps), 55)

    def test_question_checks_are_planned(self):
        records = copy.deepcopy(self.records)
        records["questions"]["senior"][6]["check"] = {"command": "curl -i http://127.0.0.1:8080/lab/status/504",
                                                      "status": 503}
        _, _, problems = m10_smoke.plan(records, self.cases)
        self.assertEqual(len(problems), 1)
        self.assertIn("question-senior-07", problems[0])

    def test_mock_checks_are_planned(self):
        records = copy.deepcopy(self.records)
        records["mocks"]["mid-level"][0]["parts"][2]["check"]["status"] = 200
        _, _, problems = m10_smoke.plan(records, self.cases)
        self.assertEqual(len(problems), 1)
        self.assertIn("mock-mid-01 part 3", problems[0])

    def test_conflicting_files_are_reported(self):
        records = copy.deepcopy(self.records)
        upload = "curl -i -F sku=CAB-010 -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo"
        records["challenges"]["junior"][0]["solution"] = {"command": upload, "status": 200,
                                                          "files": {"notes.txt": "Cable test notes\n"}}
        records["challenges"]["junior"][1]["solution"] = {"command": upload, "status": 200,
                                                          "files": {"notes.txt": "Other\n"}}
        _, files, problems = m10_smoke.plan(records, self.cases)
        self.assertEqual(files, {"notes.txt": "Cable test notes\n"})
        self.assertEqual(len(problems), 1)

    def test_problems_fail_the_run(self):
        records = {"quizzes": {"junior": [], "mid-level": [], "senior": []},
                   "challenges": {"junior": [{"id": "challenge-junior-01", "solution": {
                       "command": "curl -i http://127.0.0.1:8080/products/1", "status": 500}}],
                       "mid-level": [], "senior": []}}
        with patch("builtins.print"), patch.object(Path, "read_text", return_value=json.dumps(records)):
            self.assertEqual(m10_smoke.run(), 1)


if __name__ == "__main__":
    unittest.main()
