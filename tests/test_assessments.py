import copy
import json
import re
import unittest
from pathlib import Path

from scripts import assessments
from scripts.assessments import (LEVELS, RECORDS, assessment_errors, pages, published_kinds, record_errors,
                                 render)
from scripts.reference import CATALOG, LOCALES
from scripts.validate_curriculum import parse_json, validate_manifest

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)]+)\)")


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class AssessmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = load("curriculum/manifest.json")
        cls.schema = load("schemas/curriculum-manifest.schema.json")
        cls.records = load(RECORDS)
        cls.entries = {e["id"]: e for e in cls.manifest["modules"][10]["entries"]}
        cls.contents = {path: (ROOT / path).read_text(encoding="utf-8") for path, _ in pages(cls.records, cls.manifest)}

    def changed(self, edit, manifest=None):
        records = copy.deepcopy(self.records)
        edit(records)
        return record_errors(records, manifest or self.manifest)

    def quiz(self, records, level="junior", n=0):
        return records["quizzes"][level][n]

    def challenge(self, records, level="junior", n=0):
        return records["challenges"][level][n]

    def question(self, records, level="junior", n=1):
        return records["questions"][level][n]

    def mock(self, records, level="junior"):
        return records["mocks"][level][0]

    def test_records_match_manifest_and_pages(self):
        self.assertEqual(record_errors(self.records, self.manifest), [])
        self.assertEqual(assessment_errors(self.records, self.manifest, self.contents), [])
        self.assertEqual(sorted(published_kinds(self.manifest)), ["challenges", "mocks", "questions", "quizzes"])
        self.assertEqual(len(self.contents), 24)
        inventory = self.manifest["inventory"]
        for rank, level in enumerate(LEVELS):
            self.assertEqual(len(self.records["quizzes"][level]), inventory["quizzes"][rank])
            self.assertEqual(len(self.records["challenges"][level]), inventory["challenges"][rank])
            self.assertEqual(len(self.records["questions"][level]), inventory["technicalQuestions"][rank])
            self.assertEqual(len(self.records["mocks"][level]), inventory["mocks"][rank])
            self.assertEqual(sum(p["minutes"] for p in self.mock(self.records, level)["parts"]),
                             inventory["mockMinutes"][rank])
        total = sum(len(items) for kind in self.records.values() for items in kind.values())
        self.assertEqual(total, 75)
        self.assertEqual(total, inventory["assessmentRecords"])
        manifest = copy.deepcopy(self.manifest)
        manifest["inventory"]["assessmentRecords"] = 74
        self.assertTrue(self.changed(lambda r: None, manifest))

    def test_records_are_strict_json(self):
        text = (ROOT / RECORDS).read_text(encoding="utf-8")
        self.assertEqual(parse_json(text), self.records)
        self.assertTrue(text.endswith("}\n") and "\r" not in text)

    def test_ids_are_stable_and_sequential(self):
        self.assertEqual(self.quiz(self.records, "mid-level", 11)["id"], "quiz-mid-12")
        self.assertEqual(self.challenge(self.records, "senior", 3)["id"], "challenge-senior-04")
        self.assertEqual(self.question(self.records, "senior", 7)["id"], "question-senior-08")
        self.assertTrue(self.changed(lambda r: self.question(r).update(id="question-junior-01")))
        self.assertEqual(self.mock(self.records, "senior")["id"], "mock-senior-01")
        self.assertTrue(self.changed(lambda r: self.mock(r).update(id="mock-junior-02")))
        self.assertTrue(self.changed(lambda r: self.quiz(r).update(id="quiz-junior-99")))
        self.assertTrue(self.changed(lambda r: r["quizzes"]["junior"].reverse()))

    def test_answers_are_balanced(self):
        for level in LEVELS:
            answers = [q["answer"] for q in self.records["quizzes"][level]]
            self.assertEqual(sorted(answers), [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3])
        self.assertTrue(self.changed(lambda r: self.quiz(r).update(answer=(self.quiz(r)["answer"] + 1) % 4)))
        for bad in (4, -1, "1", True, None):
            with self.subTest(answer=bad):
                self.assertTrue(self.changed(lambda r: self.quiz(r).update(answer=bad)))

    def test_lessons_must_be_published_and_at_or_below_the_level(self):
        self.assertTrue(self.changed(lambda r: self.quiz(r).update(lesson="m04.pagination")))       # mid lesson
        self.assertTrue(self.changed(lambda r: self.quiz(r).update(lesson="m99.unknown")))
        self.assertTrue(self.changed(lambda r: self.quiz(r).update(lesson="m09.methods")))          # not a lesson
        self.assertEqual(self.changed(lambda r: self.quiz(r, "senior").update(lesson="m00.url-anatomy")), [])
        self.assertTrue(self.changed(lambda r: self.challenge(r).update(lessons=["m06.webhooks"])))
        self.assertTrue(self.changed(lambda r: self.challenge(r).update(lessons=[])))
        self.assertTrue(self.changed(lambda r: self.challenge(r).update(lessons=["m01.post", "m01.post"])))
        self.assertTrue(self.changed(lambda r: self.challenge(r).update(lessons="m01.post")))

    def test_question_text_rules(self):
        for bad in ("Use <b>bold</b>.", "A `code` span.", "Two\nlines.", "An &amp; entity.", " ", None, 5):
            with self.subTest(bad=bad):
                self.assertTrue(self.changed(lambda r: self.quiz(r)["prompt"].update({"pt-BR": bad})))
                self.assertTrue(self.changed(lambda r: self.quiz(r)["options"][2].update({"es": bad})))
                self.assertTrue(self.changed(lambda r: self.challenge(r)["hint"].update({"en": bad})))
        self.assertTrue(self.changed(lambda r: self.quiz(r)["options"].pop()))
        self.assertTrue(self.changed(lambda r: self.quiz(r)["options"][1].update(self.quiz(r)["options"][0])))
        self.assertTrue(self.changed(lambda r: self.quiz(r)["explanation"].pop("es")))
        self.assertTrue(self.changed(lambda r: self.quiz(r).update(note="x")))
        self.assertTrue(self.changed(lambda r: self.quiz(r).pop("explanation")))
        self.assertTrue(self.changed(lambda r: self.challenge(r).pop("hint")))
        self.assertTrue(self.changed(lambda r: self.challenge(r).update(note="x")))

    def test_interview_question_rules(self):
        self.assertTrue(self.changed(lambda r: self.question(r).update(lessons=["m04.pagination"])))   # mid lesson
        self.assertEqual(self.changed(lambda r: self.question(r, "senior").update(lessons=["m00.url-anatomy"])), [])
        self.assertTrue(self.changed(lambda r: self.question(r).update(lessons=[])))
        for field in ("question", "answer", "pitfall", "followUp", "points", "lessons", "id"):
            with self.subTest(missing=field):
                self.assertTrue(self.changed(lambda r: self.question(r).pop(field)))
        self.assertTrue(self.changed(lambda r: self.question(r).update(rubric="x")))
        for bad in ("Use <b>bold</b>.", "A `code` span.", "Two\nlines.", "An &amp; entity.", " ", None):
            with self.subTest(bad=bad):
                self.assertTrue(self.changed(lambda r: self.question(r)["followUp"].update({"es": bad})))
                self.assertTrue(self.changed(lambda r: self.question(r)["points"][1].update({"pt-BR": bad})))
        self.assertTrue(self.changed(lambda r: self.question(r)["points"].pop()))
        self.assertTrue(self.changed(lambda r: self.question(r)["points"].append(self.question(r)["points"][0])))
        self.assertTrue(self.changed(lambda r: self.question(r)["points"][2].update(self.question(r)["points"][0])))
        # A checked status must appear in the model answer in every language; the check itself is optional.
        self.assertEqual(self.question(self.records)["check"]["status"], 201)
        self.assertTrue(self.changed(lambda r: self.question(r)["check"].update(status=200)))
        self.assertTrue(self.changed(lambda r: self.question(r)["answer"].update(
            {"pt-BR": "GET busca dados e POST envia um corpo."})))
        self.assertTrue(self.changed(lambda r: self.question(r).update(
            check={"command": "curl -i https://example.com/", "status": 201})))
        self.assertEqual(self.changed(lambda r: self.question(r).pop("check")), [])
        self.assertNotIn("check", self.question(self.records, "junior", 0))

    def test_mock_interview_rules(self):
        part = lambda r, n=1, level="junior": self.mock(r, level)["parts"][n]
        self.assertEqual(part(self.records)["questions"], ["question-junior-02", "question-junior-04", "question-junior-07"])
        # Time: the parts must add up to the inventory length of the level.
        self.assertTrue(self.changed(lambda r: part(r).update(minutes=11)))
        for bad in (0, -5, "10", 2.5, True):
            with self.subTest(minutes=bad):
                self.assertTrue(self.changed(lambda r: part(r).update(minutes=bad)))
        # Questions from the bank: existing, at or below the level, no repeats.
        self.assertTrue(self.changed(lambda r: part(r).update(questions=["question-mid-01"])))
        self.assertTrue(self.changed(lambda r: part(r).update(questions=["question-junior-99"])))
        self.assertTrue(self.changed(lambda r: part(r).update(questions=["question-junior-02", "question-junior-02"])))
        self.assertTrue(self.changed(lambda r: part(r).update(questions=[])))
        self.assertEqual(self.changed(lambda r: part(r, 1, "senior").update(questions=["question-junior-01"])), [])
        self.assertTrue(self.changed(lambda r: r.update(questions={"junior": [], "mid-level": [], "senior": []})))
        # A checked status must appear in what the interviewer looks for.
        self.assertEqual(part(self.records, 2)["check"]["status"], 201)
        self.assertTrue(self.changed(lambda r: part(r, 2)["check"].update(status=204)))
        self.assertTrue(self.changed(lambda r: part(r, 2)["expected"].update({"es": "Crea el producto."})))
        self.assertTrue(self.changed(lambda r: part(r, 2).update(
            check={"command": "curl -s https://example.com/products", "status": 201})))
        # Model answers: every part that the bank does not answer has one, in every language.
        for level in LEVELS:
            for number, plan in enumerate(self.mock(self.records, level)["parts"]):
                self.assertEqual("answer" in plan, number != 1, (level, number))
            hands_on = self.mock(self.records, level)["parts"][2]
            for locale in LOCALES:
                self.assertIn(str(hands_on["check"]["status"]), " ".join(a[locale] for a in hands_on["answer"]))
        self.assertTrue(self.changed(lambda r: part(r, 0).update(answer=None)))
        self.assertTrue(self.changed(lambda r: part(r, 0).update(answer=[])))
        self.assertTrue(self.changed(lambda r: part(r, 0).update(answer="An API is an agreement.")))
        self.assertTrue(self.changed(lambda r: part(r, 0)["answer"][0].pop("es")))
        self.assertTrue(self.changed(lambda r: part(r, 0)["answer"].append(part(r, 0)["answer"][0])))
        self.assertTrue(self.changed(lambda r: part(r, 0)["answer"][0].update(en="Use <b>it</b>.")))
        # Shape: parts, titles, rubric and fields.
        self.assertTrue(self.changed(lambda r: self.mock(r)["parts"].__delitem__(slice(1, None))))
        self.assertTrue(self.changed(lambda r: part(r, 3)["title"].update(part(r, 2)["title"])))
        self.assertTrue(self.changed(lambda r: part(r).pop("expected")))
        self.assertTrue(self.changed(lambda r: part(r).update(note=self.mock(r)["debrief"])))
        self.assertTrue(self.changed(lambda r: self.mock(r)["rubric"].pop()))
        self.assertTrue(self.changed(lambda r: self.mock(r)["rubric"][1]["name"].update(self.mock(r)["rubric"][0]["name"])))
        self.assertTrue(self.changed(lambda r: self.mock(r)["rubric"][0].pop("weak")))
        self.assertTrue(self.changed(lambda r: self.mock(r)["rubric"][0]["strong"].update({"en": "Use <b>it</b>."})))
        self.assertTrue(self.changed(lambda r: self.mock(r).pop("debrief")))
        self.assertTrue(self.changed(lambda r: self.mock(r)["scenario"].update({"pt-BR": "Duas\nlinhas."})))
        self.assertTrue(self.changed(lambda r: self.mock(r).update(lessons=["m06.webhooks"])))
        self.assertTrue(self.changed(lambda r: self.mock(r).update(minutes=30)))

    def test_checked_commands(self):
        good = self.quiz(self.records, "junior", 1)["check"]
        self.assertEqual(good, {"command": "curl -I http://127.0.0.1:8080/products/6", "status": 200})
        for check in ({"command": "curl -I https://example.com/", "status": 200},
                      {"command": "curl -I http://127.0.0.1:8080/products/6 http://example.com/", "status": 200},
                      {"command": "wget http://127.0.0.1:8080/products/6", "status": 200},
                      {"command": "curl -I http://127.0.0.1:8080/products/6", "status": "200"},
                      {"command": "curl -I http://127.0.0.1:8080/products/6"},
                      {"command": "curl -F 'f=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo", "status": 200},
                      "curl -I http://127.0.0.1:8080/products/6"):
            with self.subTest(check=check):
                self.assertTrue(self.changed(lambda r: self.quiz(r, "junior", 1).update(check=check)))
                self.assertTrue(self.changed(lambda r: self.challenge(r).update(solution=check)))
        # The explanation must state the checked status in every language.
        self.assertTrue(self.changed(lambda r: self.quiz(r, "junior", 1)["check"].update(status=204)))
        self.assertTrue(self.changed(lambda r: self.challenge(r)["explanation"].update(
            {"es": "La respuesta muestra el producto."})))
        self.assertEqual(self.changed(lambda r: self.quiz(r, "junior", 1).pop("check")), [])

    def test_kinds_follow_the_manifest(self):
        self.assertTrue(self.changed(lambda r: r.pop("challenges")))
        self.assertTrue(self.changed(lambda r: r.update(technicalQuestions={})))
        self.assertTrue(self.changed(lambda r: r["quizzes"].pop("senior")))
        self.assertTrue(self.changed(lambda r: r["quizzes"]["senior"].pop()))
        manifest = copy.deepcopy(self.manifest)
        manifest["modules"][10]["entries"][2]["status"] = "planned"
        self.assertTrue(self.changed(lambda r: None, manifest))
        self.assertTrue(record_errors([], self.manifest))

    def test_edited_or_missing_pages_are_rejected(self):
        path = self.entries["m10.quiz-mid"]["localizedPaths"]["es"]
        contents = dict(self.contents, **{path: self.contents[path].replace("Respuesta: ", "Respuesta:", 1)})
        errors = assessment_errors(self.records, self.manifest, contents)
        self.assertEqual(len(errors), 1)
        self.assertIn(path, errors[0])
        missing = dict(self.contents)
        del missing[path]
        self.assertTrue(assessment_errors(self.records, self.manifest, missing))

    def test_validate_manifest_requires_the_records(self):
        paths = [p for m in self.manifest["modules"] for e in m["entries"] if e["status"] == "published"
                 for p in e["localizedPaths"].values()]
        contents = {p: (ROOT / p).read_text(encoding="utf-8") for p in paths}
        contents[CATALOG] = (ROOT / CATALOG).read_text(encoding="utf-8")
        self.assertIn("published assessments need a tracked " + RECORDS,
                      validate_manifest(self.manifest, self.schema, paths, contents))
        contents[RECORDS] = (ROOT / RECORDS).read_text(encoding="utf-8")
        self.assertEqual(validate_manifest(self.manifest, self.schema, paths, contents), [])

    def test_answer_key_matches_records(self):
        for level, slug in zip(LEVELS, ("m10.quiz-junior", "m10.quiz-mid", "m10.quiz-senior")):
            for locale in LOCALES:
                page = self.contents[self.entries[slug]["localizedPaths"][locale]]
                key = page.split("\n## ", 4)[4]
                for n, item in enumerate(self.records["quizzes"][level], 1):
                    letter = "ABCD"[item["answer"]]
                    self.assertIn("### %d\n\n" % n, key)
                    self.assertIn(": %s. %s\n" % (letter, item["options"][item["answer"]][locale]), key)
                    self.assertIn("### %d. %s\n" % (n, item["prompt"][locale]), page)

    def test_pages_have_the_same_structure_and_working_links(self):
        for entry_id in ("m10.quiz-junior", "m10.quiz-mid", "m10.quiz-senior", "m10.challenges",
                         "m10.technical-questions", "m10.mock-junior", "m10.mock-mid", "m10.mock-senior"):
            entry = self.entries[entry_id]
            shapes = []
            for locale in LOCALES:
                path = entry["localizedPaths"][locale]
                page = self.contents[path]
                shapes.append([(re.match(r"#+ |```|- |", line)[0]) for line in page.split("\n")])
                for target in LINK.findall(page):
                    resolved = (ROOT / path).parent / target
                    self.assertTrue(resolved.resolve().is_file(), (path, target))
            self.assertEqual(shapes[0], shapes[1])
            self.assertEqual(shapes[0], shapes[2])
        challenges = self.contents[self.entries["m10.challenges"]["localizedPaths"]["en"]]
        self.assertIn("[Previous: Senior Quiz](../quizzes/senior/README.md)", challenges)
        self.assertIn("[Next: Technical Interview Questions](../interviews/questions/README.md)", challenges)
        questions = self.contents[self.entries["m10.technical-questions"]["localizedPaths"]["en"]]
        self.assertIn("[Previous: Challenges](../../challenges/README.md)", questions)
        self.assertIn("[Next: Junior Mock Interview](../mocks/junior/README.md)", questions)
        senior = self.contents[self.entries["m10.mock-senior"]["localizedPaths"]["en"]]
        self.assertNotIn("Next:", senior)                           # the last entry of the guide
        self.assertIn("[Previous: Mid-level Mock Interview](../mid/README.md)", senior)
        self.assertIn("Length: 60 minutes.", senior)
        self.assertIn("- [Senior 3 · How do you design webhooks that are secure and reliable?](../../questions/README.md)",
                      senior)
        self.assertEqual(len(re.findall(r"^### \d+\. .+ · \d+ min$", senior, re.M)), 5)
        self.assertEqual(len(re.findall(r"^Strong: ", senior, re.M)), 4)
        headings = re.findall(r"^### (.+)$", questions, re.M)
        self.assertEqual(len(headings), 24)
        self.assertEqual(len(re.findall(r"^- 3, strong", questions, re.M)), 1)
        self.assertEqual(len(re.findall(r"^Model answer: ", questions, re.M)), 24)
        self.assertEqual(len(re.findall(r"^Check on the Practice API, status \d+:$", questions, re.M)), 17)
        headings = re.findall(r"^### (.+)$", challenges, re.M)
        self.assertEqual(len(headings), len(set(headings)), "duplicate headings")
        self.assertEqual(len(headings), 24)

    def test_render_is_deterministic(self):
        entry = self.entries["m10.challenges"]
        self.assertEqual(render(entry, self.records, self.manifest, "pt-BR"),
                         render(entry, self.records, self.manifest, "pt-BR"))

    def test_main_check(self):
        self.assertEqual(assessments.main([]), 0)


if __name__ == "__main__":
    unittest.main()
