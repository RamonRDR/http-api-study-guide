"""Render the M10 assessment pages from the canonical records, or check them.

curriculum/assessments.json is the single source of the quizzes and challenges:
each record carries its text in the three locales, the lessons it draws on and,
where a status is part of the answer, the checked command that shows it. The
Markdown pages under quizzes/ and challenges/ are generated from it and must
match it exactly; the curriculum validator enforces that.

    python -m scripts.assessments --write   regenerate the pages
    python -m scripts.assessments           check them (exit 1 on a difference)
"""
import json
import posixpath
import re
import sys

from scripts.reference import (FILES_LINE, FOREIGN_URL, GUIDE, LANG_LABEL, LOCALES, LOOPBACK, NAV, ROOT, UNSAFE,
                               file_errors)

RECORDS = "curriculum/assessments.json"
MANIFEST = "curriculum/manifest.json"
LEVELS = ("junior", "mid-level", "senior")
SHORT = {"junior": "junior", "mid-level": "mid", "senior": "senior"}
KINDS = {"quizzes": "m10.quiz-", "challenges": "m10.challenges"}
INVENTORY_KEY = {"quizzes": "quizzes", "challenges": "challenges"}
LETTERS = "ABCD"
SECTIONS = {
    "quiz": {"en": ("Objective", "How to use this quiz", "Questions", "Answer key", "Navigation"),
             "pt-BR": ("Objetivo", "Como usar este quiz", "Perguntas", "Gabarito", "Navegação"),
             "es": ("Objetivo", "Cómo usar este cuestionario", "Preguntas", "Respuestas", "Navegación")},
    "challenge": {"en": ("Objective", "How to use these challenges", "Challenges", "Solutions", "Navigation"),
                  "pt-BR": ("Objetivo", "Como usar estes desafios", "Desafios", "Soluções", "Navegação"),
                  "es": ("Objetivo", "Cómo usar estos desafíos", "Desafíos", "Soluciones", "Navegación")},
}
INTRO = {
    "quiz": {
        "en": "Answer the twelve questions before opening the answer key. Each answer names the lesson that teaches it; when a status is part of the answer, the key shows the command that returns it on the local Inventory Practice API, checked by the guide. Aim for at least 10 correct answers, and revisit the lessons behind the ones you missed.",
        "pt-BR": "Responda às doze perguntas antes de abrir o gabarito. Cada resposta indica a lição que a ensina; quando um status faz parte da resposta, o gabarito mostra o comando que o devolve na Inventory Practice API local, verificado pelo guia. Busque pelo menos 10 acertos e revise as lições por trás das que errar.",
        "es": "Responde las doce preguntas antes de abrir las respuestas. Cada respuesta indica la lección que la enseña; cuando un estado forma parte de la respuesta, se muestra el comando que lo devuelve en la Inventory Practice API local, comprobado por la guía. Busca al menos 10 aciertos y repasa las lecciones de las que falles.",
    },
    "challenge": {
        "en": "Each challenge asks for one request against the local Inventory Practice API. Start a fresh server (python practice-api/inventory_api.py), try the task with the hint only, and then compare with the solution: the command and status shown there are checked by the guide. On Windows, type curl.exe.",
        "pt-BR": "Cada desafio pede uma requisição à Inventory Practice API local. Inicie um servidor novo (python practice-api/inventory_api.py), tente a tarefa só com a dica e depois compare com a solução: o comando e o status mostrados ali são verificados pelo guia. No Windows, digite curl.exe.",
        "es": "Cada desafío pide una solicitud a la Inventory Practice API local. Inicia un servidor nuevo (python practice-api/inventory_api.py), intenta la tarea solo con la pista y luego compárala con la solución: el comando y el estado que se muestran ahí los comprueba la guía. En Windows, escribe curl.exe.",
    },
}
LABELS = {"en": {"answer": "Answer", "lesson": "Lesson", "lessons": "Lessons", "check": "Check on the Practice API, status",
                 "task": "Task", "hint": "Hint", "status": "Expected status", "solution": "Solution", "level": {"junior": "Junior", "mid-level": "Mid-level", "senior": "Senior"}},
          "pt-BR": {"answer": "Resposta", "lesson": "Lição", "lessons": "Lições", "check": "Verificação na Practice API, status",
                    "task": "Tarefa", "hint": "Dica", "status": "Status esperado", "solution": "Solução", "level": {"junior": "Júnior", "mid-level": "Pleno", "senior": "Sênior"}},
          "es": {"answer": "Respuesta", "lesson": "Lección", "lessons": "Lecciones", "check": "Comprobación en la Practice API, estado",
                 "task": "Tarea", "hint": "Pista", "status": "Estado esperado", "solution": "Solución", "level": {"junior": "Junior", "mid-level": "Semisénior", "senior": "Sénior"}}}
QUIZ_FIELDS = {"id", "lesson", "prompt", "options", "answer", "explanation", "check"}
CHALLENGE_FIELDS = {"id", "lessons", "title", "task", "hint", "solution", "explanation"}


def prose(value):
    return (isinstance(value, dict) and set(value) == set(LOCALES)
            and all(isinstance(value[l], str) and value[l].strip() and not UNSAFE.search(value[l])
                    and not re.search(r"[\r\n]", value[l]) for l in LOCALES))


def command_errors(example):
    """A checked command: one loopback curl command, an int status, declared upload files."""
    command = example.get("command") if isinstance(example, dict) else None
    return (not isinstance(command, str) or set(example) - {"files"} != {"command", "status"}
            or file_errors(command, example) or not command.startswith("curl ")
            or re.search(r"[\r\n]", command) or LOOPBACK not in command or FOREIGN_URL.search(command)
            or type(example["status"]) is not int)


def lesson_rank(manifest):
    """Map each published lesson id to (entry, seniority rank)."""
    return {e["id"]: (e, LEVELS.index(e["recommendedSeniority"])) for m in manifest["modules"] for e in m["entries"]
            if e["type"] == "lesson" and e["status"] == "published"}


def published_kinds(manifest):
    entries = [e for m in manifest["modules"] for e in m["entries"] if e["type"] == "assessment"]
    return {kind: [e for e in entries if e["id"].startswith(prefix)] for kind, prefix in KINDS.items()
            if any(e["id"].startswith(prefix) and e["status"] == "published" for e in entries)}


def record_errors(records, manifest):
    """Check the records against the manifest, the inventory and the published lessons."""
    kinds = published_kinds(manifest)
    if not isinstance(records, dict) or set(records) != set(kinds):
        return ["assessment records must hold exactly the published kinds: %s" % sorted(kinds)]
    lessons = lesson_rank(manifest)
    errors = []
    for kind, by_level in records.items():
        if kinds[kind] and not all(e["status"] == "published" for e in kinds[kind]):
            errors.append(kind + ": publish every entry of the kind together")
        if not isinstance(by_level, dict) or set(by_level) != set(LEVELS):
            errors.append(kind + ": records must be grouped by " + ", ".join(LEVELS))
            continue
        for rank, level in enumerate(LEVELS):
            items = by_level[level]
            target = manifest["inventory"][INVENTORY_KEY[kind]][rank]
            if not isinstance(items, list) or len(items) != target or not all(isinstance(i, dict) for i in items):
                errors.append("%s %s: need %d records" % (kind, level, target))
                continue
            prefix = ("quiz" if kind == "quizzes" else "challenge") + "-" + SHORT[level] + "-"
            for n, item in enumerate(items, 1):
                rid = prefix + "%02d" % n
                if item.get("id") != rid:
                    errors.append("%s %s: record %d must have id %s" % (kind, level, n, rid))
                errors.extend(rid + ": " + e for e in (quiz_errors if kind == "quizzes" else challenge_errors)(
                    item, rank, lessons))
            if kind == "quizzes":
                answers = [i.get("answer") for i in items]
                if sorted(answers, key=str) != sorted([0, 1, 2, 3] * (target // 4), key=str):
                    errors.append("quizzes %s: each of A to D must be the answer equally often" % level)
    return errors


def lesson_errors(ids, rank, lessons):
    if not isinstance(ids, list) or not ids or len(set(map(str, ids))) != len(ids):
        return ["lessons must be a non-empty list without repeats"]
    return ["%s is not a published lesson at this level or below" % i for i in ids
            if i not in lessons or lessons[i][1] > rank]


def status_errors(example, explanation):
    if command_errors(example):
        return ["invalid checked command"]
    if prose(explanation) and not all(str(example["status"]) in explanation[l] for l in LOCALES):
        return ["the explanation must state status %d in every language" % example["status"]]
    return []


def quiz_errors(item, rank, lessons):
    errors = []
    if set(item) - QUIZ_FIELDS or not set(QUIZ_FIELDS - {"check"}) <= set(item):
        errors.append("quiz fields must be " + ", ".join(sorted(QUIZ_FIELDS)))
        return errors
    errors += lesson_errors([item["lesson"]], rank, lessons)
    for field in ("prompt", "explanation"):
        if not prose(item[field]):
            errors.append(field + " missing or not plain prose")
    options = item["options"]
    if not isinstance(options, list) or len(options) != 4 or not all(prose(o) for o in options):
        errors.append("options must be four plain-prose texts")
    elif any(len({o[l] for o in options}) != 4 for l in LOCALES):
        errors.append("options must differ in every language")
    if type(item["answer"]) is not int or not 0 <= item["answer"] < 4:
        errors.append("answer must be an index from 0 to 3")
    if "check" in item:
        errors += status_errors(item["check"], item["explanation"])
    return errors


def challenge_errors(item, rank, lessons):
    if set(item) != CHALLENGE_FIELDS:
        return ["challenge fields must be " + ", ".join(sorted(CHALLENGE_FIELDS))]
    errors = lesson_errors(item["lessons"], rank, lessons)
    for field in ("title", "task", "hint", "explanation"):
        if not prose(item[field]):
            errors.append(field + " missing or not plain prose")
    return errors + status_errors(item["solution"], item["explanation"])


def neighbors(manifest, entry):
    module = next(m for m in manifest["modules"] if m["id"] == entry["moduleId"])
    published = [e for e in module["entries"] if e["status"] == "published"]
    i = published.index(entry)
    return (published[i - 1] if i else None), (published[i + 1] if i + 1 < len(published) else None)


def render(entry, records, manifest, locale):
    """Return the Markdown page of one assessment entry in one locale."""
    path = entry["localizedPaths"][locale]
    folder = posixpath.dirname(path)
    lessons = lesson_rank(manifest)

    def rel(target):
        return posixpath.relpath(target, folder)

    def lesson_link(lesson_id):
        lesson = lessons[lesson_id][0]
        return "[%s](%s)" % (lesson["titles"][locale], rel(lesson["localizedPaths"][locale]))

    def command(example, label):
        out = ["%s %d:" % (label, example["status"]), ""]
        for name, text in sorted(example.get("files", {}).items()):
            out += [FILES_LINE[locale] % name, "", "```text", text.rstrip("\n"), "```", ""]
        return out + ["```bash", example["command"], "```", ""]

    quiz = entry["id"].startswith(KINDS["quizzes"])
    kind = "quiz" if quiz else "challenge"
    names, words = SECTIONS[kind][locale], LABELS[locale]
    out = ["# " + entry["titles"][locale], "",
           " · ".join("[%s](%s)" % (LANG_LABEL[loc], rel(entry["localizedPaths"][loc])) for loc in LOCALES), "",
           "## " + names[0], ""] + entry["objectives"][locale] + ["", "## " + names[1], "", INTRO[kind][locale], "",
                                                                  "## " + names[2], ""]
    if quiz:
        items = records["quizzes"][entry["recommendedSeniority"]]
        for n, item in enumerate(items, 1):
            out += ["### %d. %s" % (n, item["prompt"][locale]), ""]
            out += ["- %s: %s" % (LETTERS[i], o[locale]) for i, o in enumerate(item["options"])] + [""]
        out += ["## " + names[3], ""]
        for n, item in enumerate(items, 1):
            out += ["### %d" % n, "",
                    "%s: %s. %s" % (words["answer"], LETTERS[item["answer"]], item["options"][item["answer"]][locale]), "",
                    item["explanation"][locale], "",
                    "%s: %s" % (words["lesson"], lesson_link(item["lesson"])), ""]
            if "check" in item:
                out += command(item["check"], words["check"])
    else:
        solutions = []
        for level in LEVELS:
            for n, item in enumerate(records["challenges"][level], 1):
                name = "%s %d · %s" % (words["level"][level], n, item["title"][locale])
                out += ["### " + name, "",
                        "%s: %s" % (words["task"], item["task"][locale]), "",
                        "%s: %s" % (words["hint"], item["hint"][locale]), "",
                        "%s: %s" % (words["lessons"], ", ".join(lesson_link(i) for i in item["lessons"])), ""]
                solutions += ["### %s: %s" % (words["solution"], name), ""] + command(item["solution"], words["status"]) + [item["explanation"][locale], ""]
        out += ["## " + names[3], ""] + solutions
    previous, following = neighbors(manifest, entry)
    nav = ["[%s](%s)" % (NAV[locale][0], rel(GUIDE[locale]))]
    if previous:
        nav.append("[%s: %s](%s)" % (NAV[locale][1], previous["titles"][locale], rel(previous["localizedPaths"][locale])))
    if following:
        nav.append("[%s: %s](%s)" % (NAV[locale][2], following["titles"][locale], rel(following["localizedPaths"][locale])))
    out += ["## " + names[4], "", " · ".join(nav), ""]
    return "\n".join(out)


def pages(records, manifest):
    """Yield (path, expected Markdown) for every published assessment entry with records."""
    for kind, entries in published_kinds(manifest).items():
        if kind not in ("quizzes", "challenges"):
            continue
        for entry in entries:
            for locale in LOCALES:
                yield entry["localizedPaths"][locale], render(entry, records, manifest, locale)


def assessment_errors(records, manifest, contents):
    errors = record_errors(records, manifest)
    if errors:
        return errors
    for path, expected in pages(records, manifest):
        if contents.get(path) != expected:
            errors.append(path + ": assessment page differs from " + RECORDS + " (run python -m scripts.assessments --write)")
    return errors


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    records = json.loads((ROOT / RECORDS).read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
    errors = record_errors(records, manifest)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if "--write" in argv:
        count = 0
        for path, text in pages(records, manifest):
            target = ROOT / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8", newline="\n")
            count += 1
        print("Assessments: wrote %d pages." % count)
        return 0
    contents = {}
    for path, _ in pages(records, manifest):
        target = ROOT / path
        contents[path] = target.read_text(encoding="utf-8") if target.is_file() else None
    errors = assessment_errors(records, manifest, contents)
    for error in errors:
        print(error, file=sys.stderr)
    total = sum(len(items) for by_level in records.values() for items in by_level.values())
    print("Assessments: %d kinds; %d records; %d errors." % (len(records), total, len(errors)))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
