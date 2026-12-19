"""M10 assessment commands checked against the Inventory Practice API.

Every command in curriculum/assessments.json (quiz answer checks, challenge
solutions, interview question checks and mock interview parts) must be one of
the commands the lessons and projects already check, with the same status; it
then runs on its own freshly started server, with urllib and curl, against
that lesson's expected response. The assessment pages are never executed; they
are generated from the records by scripts/assessments.py.
"""
import json
import sys

from scripts.assessments import RECORDS
from scripts.lesson_smoke import normalized, run_module
from scripts.m09_smoke import known_cases
from scripts.reference import ROOT


def commands(records):
    """Yield (record id, command, status, files) for every checked command in the records."""
    for kind, by_level in records.items():
        for items in by_level.values():
            for item in items:
                if kind == "mocks":
                    examples = [("%s part %d" % (item["id"], n), part.get("check"))
                                for n, part in enumerate(item.get("parts", []), 1)]
                else:
                    examples = [(item["id"], item.get("solution") if kind == "challenges" else item.get("check"))]
                for rid, example in examples:
                    if example:
                        yield rid, example["command"], example["status"], example.get("files", {})


def plan(records, cases):
    """Return (steps, files, problems): each command paired with a lesson's expected case."""
    steps, files, problems = [], {}, []
    for rid, command, status, declared in commands(records):
        for name, text in declared.items():
            if files.setdefault(name, text) != text:
                problems.append("%s: %s differs from another record's %s" % (rid, name, name))
        matches = [(lesson, expected) for lesson, expected in cases.get(normalized(command), ())
                   if expected["status"] == status]
        if not matches:
            problems.append("%s: command is not a checked lesson command with status %d: %s" % (rid, status, command))
            continue
        lesson, expected = matches[0]
        steps.append(("%s (as %s)" % (rid, lesson), ((command, expected),)))
    return steps, files, problems


def run(require_curl=None):
    records = json.loads((ROOT / RECORDS).read_text(encoding="utf-8"))
    steps, files, problems = plan(records, known_cases())
    for problem in problems:
        print("FAIL " + problem)
    print("M10 commands: %d in the records, %d problems." % (len(list(commands(records))), len(problems)))
    return len(problems) + run_module("M10", steps, files, require_curl)


if __name__ == "__main__":
    sys.exit(1 if run() else 0)
