"""M09 reference examples checked against the Inventory Practice API.

Every example in reference/catalog.json must be one of the commands the lessons
and projects already check, with the same status; it then runs on its own
freshly started server, with urllib and curl, against that lesson's expected
response. Files an example uploads come only from the catalog, the same text
the reference page asks the reader to create. The reference pages are never
executed; they are generated from the catalog by scripts/reference.py.
"""
import json
import sys

from scripts import (m01_smoke, m02_smoke, m03_smoke, m04_smoke, m05_smoke, m06_smoke, m07_smoke,
                     m08_smoke)
from scripts.lesson_smoke import normalized, run_module
from scripts.reference import CATALOG, ROOT

SOURCES = (("M01", m01_smoke.LESSONS), ("M02", m02_smoke.LESSONS), ("M03", m03_smoke.LESSONS),
           ("M04", m04_smoke.LESSONS), ("M05", m05_smoke.LESSONS), ("M06", m06_smoke.LESSONS),
           ("M07", m07_smoke.LESSONS), ("M08", m08_smoke.PROJECTS))


def known_cases(sources=SOURCES):
    """Map each checked command, normalized, to its (lesson, expected case) list."""
    cases = {}
    for _, lessons in sources:
        for lesson, steps in lessons:
            for command, expected in steps:
                cases.setdefault(normalized(command), []).append((lesson, expected))
    return cases


def examples(catalog):
    """Yield (category id, entry name, command, status) for every catalog example."""
    for category in catalog["categories"]:
        for item in category["entries"]:
            if "example" in item:
                yield category["id"], item["name"], item["example"]["command"], item["example"]["status"]


def example_files(catalog):
    """Return (files, problems): the files declared by catalog examples, which must agree by name."""
    files, problems = {}, []
    for category in catalog["categories"]:
        for item in category["entries"]:
            for name, text in item.get("example", {}).get("files", {}).items():
                if files.setdefault(name, text) != text:
                    problems.append("%s %s: %s differs from another example's %s" % (category["id"], item["name"], name, name))
    return files, problems


def plan(catalog, cases):
    """Return (steps to run, problems): each example paired with a lesson's expected case."""
    steps, problems = [], []
    for cid, name, command, status in examples(catalog):
        matches = [(lesson, expected) for lesson, expected in cases.get(normalized(command), ())
                   if expected["status"] == status]
        if not matches:
            problems.append("%s %s: example is not a checked lesson command with status %d: %s"
                            % (cid, name, status, command))
            continue
        lesson, expected = matches[0]
        steps.append(("%s %s (as %s)" % (cid, name, lesson), ((command, expected),)))
    return steps, problems


def run(require_curl=None):
    catalog = json.loads((ROOT / CATALOG).read_text(encoding="utf-8"))
    steps, problems = plan(catalog, known_cases())
    files, file_problems = example_files(catalog)
    for problem in problems + file_problems:
        print("FAIL " + problem)
    print("M09 examples: %d in the catalog, %d not found in the lessons, %d file conflicts."
          % (len(list(examples(catalog))), len(problems), len(file_problems)))
    return len(problems) + len(file_problems) + run_module("M09", steps, files, require_curl)


if __name__ == "__main__":
    sys.exit(1 if run() else 0)
