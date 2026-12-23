"""Render the M10 assessment pages from the canonical records, or check them.

curriculum/assessments.json is the single source of the quizzes, challenges,
technical interview questions and mock interviews:
each record carries its text in the three locales, the lessons it draws on and,
where a status is part of the answer, the checked command that shows it. The
Markdown pages under quizzes/, challenges/ and interviews/ are generated from it and must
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
KINDS = {"quizzes": "m10.quiz-", "challenges": "m10.challenges", "questions": "m10.technical-questions",
         "mocks": "m10.mock-"}
INVENTORY_KEY = {"quizzes": "quizzes", "challenges": "challenges", "questions": "technicalQuestions", "mocks": "mocks"}
RECORD_PREFIX = {"quizzes": "quiz", "challenges": "challenge", "questions": "question", "mocks": "mock"}
LETTERS = "ABCD"
SECTIONS = {
    "quiz": {"en": ("Objective", "How to use this quiz", "Questions", "Answer key", "Navigation"),
             "pt-BR": ("Objetivo", "Como usar este quiz", "Perguntas", "Gabarito", "Navegação"),
             "es": ("Objetivo", "Cómo usar este cuestionario", "Preguntas", "Respuestas", "Navegación")},
    "challenge": {"en": ("Objective", "How to use these challenges", "Challenges", "Solutions", "Navigation"),
                  "pt-BR": ("Objetivo", "Como usar estes desafios", "Desafios", "Soluções", "Navegação"),
                  "es": ("Objetivo", "Cómo usar estos desafíos", "Desafíos", "Soluciones", "Navegación")},
    "question": {"en": ("Objective", "How to use these questions", "Scoring rubric", "Questions", "Navigation"),
                 "pt-BR": ("Objetivo", "Como usar estas perguntas", "Rubrica de pontuação", "Perguntas", "Navegação"),
                 "es": ("Objetivo", "Cómo usar estas preguntas", "Rúbrica de puntuación", "Preguntas", "Navegación")},
    "mock": {"en": ("Objective", "How to run this mock", "Interview plan", "Scoring rubric", "Navigation"),
             "pt-BR": ("Objetivo", "Como fazer este simulado", "Roteiro da entrevista", "Rubrica de pontuação", "Navegação"),
             "es": ("Objetivo", "Cómo hacer este simulacro", "Guion de la entrevista", "Rúbrica de puntuación", "Navegación")},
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
    "question": {
        "en": "Read one question, cover the rest and answer it out loud in two to three minutes, as you would in an interview. Then compare your answer with the key points and score it with the rubric below; the model answer, the common pitfall and the follow-up help you prepare the next attempt. When a status is part of the answer, the command that returns it on the local Inventory Practice API is shown and checked by the guide.",
        "pt-BR": "Leia uma pergunta, cubra o resto e responda em voz alta em dois a três minutos, como faria em uma entrevista. Depois compare sua resposta com os pontos-chave e dê a nota pela rubrica abaixo; a resposta modelo, o erro comum e a pergunta de acompanhamento ajudam a preparar a próxima tentativa. Quando um status faz parte da resposta, o comando que o devolve na Inventory Practice API local aparece e é verificado pelo guia.",
        "es": "Lee una pregunta, tapa el resto y respóndela en voz alta en dos o tres minutos, como harías en una entrevista. Luego compara tu respuesta con los puntos clave y puntúala con la rúbrica de abajo; la respuesta modelo, el error común y la pregunta de seguimiento te ayudan a preparar el siguiente intento. Cuando un estado forma parte de la respuesta, se muestra el comando que lo devuelve en la Inventory Practice API local, comprobado por la guía.",
    },
}
MOCK_INTRO = {
    "en": "Run the mock with a partner who plays the interviewer and reads this plan, or alone by recording yourself and answering out loud. Set a timer for each part and move on when it ends. The person being interviewed should not read the Look for notes or the rubric beforehand. Start a fresh Practice API (python practice-api/inventory_api.py) before the hands-on part; on Windows, type curl.exe. The command shown in the plan is checked by the guide.",
    "pt-BR": "Faça o simulado com uma pessoa parceira que faz o papel de quem entrevista e lê este roteiro, ou sozinho, gravando-se e respondendo em voz alta. Marque o tempo de cada etapa e siga em frente quando ele acabar. Quem é entrevistado não deve ler antes as notas O que observar nem a rubrica. Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da parte prática; no Windows, digite curl.exe. O comando mostrado no roteiro é verificado pelo guia.",
    "es": "Haz el simulacro con una persona compañera que hace de entrevistadora y lee este guion, o a solas, grabándote y respondiendo en voz alta. Mide el tiempo de cada parte y sigue cuando termine. Quien es entrevistado no debe leer antes las notas Qué observar ni la rúbrica. Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la parte práctica; en Windows, escribe curl.exe. El comando que se muestra en el guion lo comprueba la guía.",
}
# Only shown when the parts have model answers, so that the locked 1.0.0 pages still render as published.
MOCK_ANSWERS = {
    "en": "The person being interviewed should not read the model answers beforehand either. A model answer is one good answer, not a text to memorize: where a part asks about your experience, tell your own story.",
    "pt-BR": "Quem é entrevistado também não deve ler antes as respostas modelo. Uma resposta modelo é uma boa resposta, não um texto para decorar: quando a etapa pergunta sobre a sua experiência, conte a sua própria história.",
    "es": "Quien es entrevistado tampoco debe leer antes las respuestas modelo. Una respuesta modelo es una buena respuesta, no un texto para memorizar: cuando la parte pregunta por tu experiencia, cuenta tu propia historia.",
}
MOCK_SCALE = {
    "en": "Score each criterion from 0 to 3: 3 matches the strong description, 2 is close to it, 1 shows only part of it and 0 matches the needs-work description. A total of 9 or more out of 12 means you are ready for this level.",
    "pt-BR": "Dê a cada critério uma nota de 0 a 3: 3 corresponde à descrição forte, 2 chega perto dela, 1 mostra só parte dela e 0 corresponde à descrição de precisa melhorar. Um total de 9 ou mais de 12 indica que você está pronto para este nível.",
    "es": "Puntúa cada criterio de 0 a 3: 3 corresponde a la descripción sólida, 2 se acerca a ella, 1 muestra solo una parte y 0 corresponde a la descripción de necesita mejorar. Un total de 9 o más de 12 indica que estás listo para este nivel.",
}
RUBRIC = {
    "en": ["3, strong: covers all three key points accurately, with a concrete example and no pitfall.",
           "2, good: covers two key points accurately, or all three with a minor slip.",
           "1, partial: covers one key point, or the answer is vague or partly wrong.",
           "0, not yet: misses the key points or falls into the common pitfall."],
    "pt-BR": ["3, forte: cobre os três pontos-chave com precisão, com um exemplo concreto e sem cair no erro comum.",
              "2, bom: cobre dois pontos-chave com precisão, ou os três com um pequeno deslize.",
              "1, parcial: cobre um ponto-chave, ou a resposta é vaga ou parcialmente errada.",
              "0, ainda não: deixa de lado os pontos-chave ou cai no erro comum."],
    "es": ["3, sólida: cubre los tres puntos clave con precisión, con un ejemplo concreto y sin caer en el error común.",
           "2, buena: cubre dos puntos clave con precisión, o los tres con un pequeño desliz.",
           "1, parcial: cubre un punto clave, o la respuesta es vaga o en parte incorrecta.",
           "0, todavía no: omite los puntos clave o cae en el error común."],
}
RUBRIC_TARGET = {"en": "Aim for an average of at least 2 in your level before moving on.",
                 "pt-BR": "Busque uma média de pelo menos 2 no seu nível antes de seguir.",
                 "es": "Busca una media de al menos 2 en tu nivel antes de seguir."}
LABELS = {"en": {"answer": "Answer", "lesson": "Lesson", "lessons": "Lessons", "check": "Check on the Practice API, status",
                 "task": "Task", "hint": "Hint", "status": "Expected status", "solution": "Solution",
                 "points": "Key points", "model": "Model answer", "pitfall": "Common pitfall", "follow": "Follow-up",
                 "scenario": "Scenario", "length": "Length: %d minutes.", "minutes": "%d min", "prompt": "Prompt", "look": "Look for",
                 "bank": "Questions from the bank", "strong": "Strong", "weak": "Needs work", "debrief": "After the mock", "level": {"junior": "Junior", "mid-level": "Mid-level", "senior": "Senior"}},
          "pt-BR": {"answer": "Resposta", "lesson": "Lição", "lessons": "Lições", "check": "Verificação na Practice API, status",
                    "task": "Tarefa", "hint": "Dica", "status": "Status esperado", "solution": "Solução",
                    "points": "Pontos-chave", "model": "Resposta modelo", "pitfall": "Erro comum", "follow": "Pergunta de acompanhamento",
                    "scenario": "Cenário", "length": "Duração: %d minutos.", "minutes": "%d min", "prompt": "Pedido", "look": "O que observar",
                    "bank": "Perguntas do banco", "strong": "Forte", "weak": "Precisa melhorar", "debrief": "Depois do simulado", "level": {"junior": "Júnior", "mid-level": "Pleno", "senior": "Sênior"}},
          "es": {"answer": "Respuesta", "lesson": "Lección", "lessons": "Lecciones", "check": "Comprobación en la Practice API, estado",
                 "task": "Tarea", "hint": "Pista", "status": "Estado esperado", "solution": "Solución",
                 "points": "Puntos clave", "model": "Respuesta modelo", "pitfall": "Error común", "follow": "Pregunta de seguimiento",
                 "scenario": "Escenario", "length": "Duración: %d minutos.", "minutes": "%d min", "prompt": "Consigna", "look": "Qué observar",
                 "bank": "Preguntas del banco", "strong": "Sólida", "weak": "Necesita mejorar", "debrief": "Después del simulacro", "level": {"junior": "Junior", "mid-level": "Semisénior", "senior": "Sénior"}}}
QUIZ_FIELDS = {"id", "lesson", "prompt", "options", "answer", "explanation", "check"}
CHALLENGE_FIELDS = {"id", "lessons", "title", "task", "hint", "solution", "explanation"}
QUESTION_FIELDS = {"id", "lessons", "question", "points", "answer", "pitfall", "followUp", "check"}
MOCK_FIELDS = {"id", "lessons", "scenario", "parts", "rubric", "debrief"}
PART_FIELDS = {"title", "minutes", "prompt", "expected", "answer", "questions", "check"}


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
    bank = question_rank(records)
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
            prefix = RECORD_PREFIX[kind] + "-" + SHORT[level] + "-"
            for n, item in enumerate(items, 1):
                rid = prefix + "%02d" % n
                if item.get("id") != rid:
                    errors.append("%s %s: record %d must have id %s" % (kind, level, n, rid))
                if kind == "mocks":
                    found = mock_errors(item, rank, lessons, bank, manifest["inventory"]["mockMinutes"][rank])
                else:
                    check = {"quizzes": quiz_errors, "challenges": challenge_errors, "questions": question_errors}[kind]
                    found = check(item, rank, lessons)
                errors.extend(rid + ": " + e for e in found)
            if kind == "quizzes":
                answers = [i.get("answer") for i in items]
                if sorted(answers, key=str) != sorted([0, 1, 2, 3] * (target // 4), key=str):
                    errors.append("quizzes %s: each of A to D must be the answer equally often" % level)
    if not errors and set(kinds) == set(KINDS):
        total = sum(len(items) for by_level in records.values() for items in by_level.values())
        if total != manifest["inventory"]["assessmentRecords"]:
            errors.append("assessment records: %d, the inventory needs %d" % (
                total, manifest["inventory"]["assessmentRecords"]))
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


def question_errors(item, rank, lessons):
    if set(item) - QUESTION_FIELDS or not set(QUESTION_FIELDS - {"check"}) <= set(item):
        return ["question fields must be " + ", ".join(sorted(QUESTION_FIELDS))]
    errors = lesson_errors(item["lessons"], rank, lessons)
    for field in ("question", "answer", "pitfall", "followUp"):
        if not prose(item[field]):
            errors.append(field + " missing or not plain prose")
    points = item["points"]
    if not isinstance(points, list) or len(points) != 3 or not all(prose(p) for p in points):
        errors.append("points must be three plain-prose texts")
    elif any(len({p[l] for p in points}) != 3 for l in LOCALES):
        errors.append("points must differ in every language")
    if "check" in item:
        errors += status_errors(item["check"], item["answer"])
    return errors


def question_rank(records):
    """Map each interview question id in the records to its seniority rank."""
    by_level = records.get("questions") if isinstance(records, dict) else None
    if not isinstance(by_level, dict):
        return {}
    return {item.get("id"): rank for rank, level in enumerate(LEVELS)
            for item in (by_level.get(level) if isinstance(by_level.get(level), list) else []) if isinstance(item, dict)}


def mock_errors(item, rank, lessons, bank, minutes):
    if set(item) != MOCK_FIELDS:
        return ["mock fields must be " + ", ".join(sorted(MOCK_FIELDS))]
    errors = lesson_errors(item["lessons"], rank, lessons)
    for field in ("scenario", "debrief"):
        if not prose(item[field]):
            errors.append(field + " missing or not plain prose")
    parts = item["parts"]
    if not isinstance(parts, list) or not 3 <= len(parts) <= 6 or not all(isinstance(p, dict) for p in parts):
        return errors + ["parts must be a list of 3 to 6 parts"]
    for n, part in enumerate(parts, 1):
        where = "part %d: " % n
        if set(part) - PART_FIELDS or not {"title", "minutes", "prompt", "expected"} <= set(part):
            errors.append(where + "fields must be " + ", ".join(sorted(PART_FIELDS)))
            continue
        if type(part["minutes"]) is not int or part["minutes"] < 1:
            errors.append(where + "minutes must be a positive integer")
        for field in ("title", "prompt", "expected"):
            if not prose(part[field]):
                errors.append(where + field + " missing or not plain prose")
        if "questions" in part:
            ids = part["questions"]
            if not isinstance(ids, list) or not ids or len(set(map(str, ids))) != len(ids):
                errors.append(where + "questions must be a non-empty list without repeats")
            else:
                errors += [where + "%s is not an interview question at this level or below" % i for i in ids
                           if i not in bank or bank[i] > rank]
        # Optional here, because release 1.0.0, which the reference consumer validates, has no
        # model answers; tests/test_assessments.py requires them in the current records.
        if "answer" in part:
            answer = part["answer"]
            if not isinstance(answer, list) or not 1 <= len(answer) <= 8 or not all(prose(a) for a in answer):
                errors.append(where + "answer must be a list of 1 to 8 plain-prose texts")
            elif any(len({a[l] for a in answer}) != len(answer) for l in LOCALES):
                errors.append(where + "answer texts must differ in every language")
        if "check" in part:
            errors += [where + e for e in status_errors(part["check"], part["expected"])]
    if not errors:
        if sum(p["minutes"] for p in parts) != minutes:
            errors.append("parts must add up to %d minutes" % minutes)
        if any(len({p["title"][l] for p in parts}) != len(parts) for l in LOCALES):
            errors.append("part titles must differ in every language")
    rubric = item["rubric"]
    if (not isinstance(rubric, list) or len(rubric) != 4 or not all(isinstance(c, dict) for c in rubric)
            or not all(set(c) == {"name", "strong", "weak"} and all(prose(c[f]) for f in c) for c in rubric)):
        errors.append("rubric must be four criteria with plain-prose name, strong and weak")
    elif any(len({c["name"][l] for c in rubric}) != 4 for l in LOCALES):
        errors.append("rubric criteria must differ in every language")
    return errors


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
    kind = ("quiz" if quiz else "question" if entry["id"] == KINDS["questions"]
            else "mock" if entry["id"].startswith(KINDS["mocks"]) else "challenge")
    names, words = SECTIONS[kind][locale], LABELS[locale]
    out = ["# " + entry["titles"][locale], "",
           " · ".join("[%s](%s)" % (LANG_LABEL[loc], rel(entry["localizedPaths"][loc])) for loc in LOCALES), "",
           "## " + names[0], ""] + entry["objectives"][locale] + ["", "## " + names[1], "",
                                                                  (MOCK_INTRO if kind == "mock" else INTRO[kind])[locale], "",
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
    elif kind == "mock":
        level = entry["recommendedSeniority"]
        item = records["mocks"][level][0]
        if any("answer" in part for part in item["parts"]):
            out[-2:-2] = [MOCK_ANSWERS[locale], ""]     # before the plan heading
        bank = next(e for m in manifest["modules"] for e in m["entries"] if e["id"] == KINDS["questions"])
        questions = {q["id"]: (lv, n, q) for lv in LEVELS for n, q in enumerate(records["questions"][lv], 1)}
        out += ["%s: %s" % (words["scenario"], item["scenario"][locale]), "",
                words["length"] % sum(p["minutes"] for p in item["parts"]), ""]
        for n, part in enumerate(item["parts"], 1):
            out += ["### %d. %s · %s" % (n, part["title"][locale], words["minutes"] % part["minutes"]), "",
                    "%s: %s" % (words["prompt"], part["prompt"][locale]), ""]
            if "questions" in part:
                out += [words["bank"] + ":", ""]
                for qid in part["questions"]:
                    lv, qn, q = questions[qid]
                    out.append("- [%s %d · %s](%s)" % (words["level"][lv], qn, q["question"][locale],
                                                       rel(bank["localizedPaths"][locale])))
                out.append("")
            out += ["%s: %s" % (words["look"], part["expected"][locale]), ""]
            if "answer" in part:
                out += [words["model"] + ":", ""] + ["- " + a[locale] for a in part["answer"]] + [""]
            if "check" in part:
                out += command(part["check"], words["check"])
        out += ["## " + names[3], "", MOCK_SCALE[locale], ""]
        for criterion in item["rubric"]:
            out += ["### " + criterion["name"][locale], "",
                    "%s: %s" % (words["strong"], criterion["strong"][locale]), "",
                    "%s: %s" % (words["weak"], criterion["weak"][locale]), ""]
        out += ["%s: %s" % (words["debrief"], item["debrief"][locale]), "",
                "%s: %s" % (words["lessons"], ", ".join(lesson_link(i) for i in item["lessons"])), ""]
    elif kind == "question":
        out += ["- " + line for line in RUBRIC[locale]] + ["", RUBRIC_TARGET[locale], "", "## " + names[3], ""]
        for level in LEVELS:
            for n, item in enumerate(records["questions"][level], 1):
                out += ["### %s %d · %s" % (words["level"][level], n, item["question"][locale]), "",
                        words["points"] + ":", ""] + ["- " + p[locale] for p in item["points"]] + [""]
                out += ["%s: %s" % (words["model"], item["answer"][locale]), "",
                        "%s: %s" % (words["pitfall"], item["pitfall"][locale]), "",
                        "%s: %s" % (words["follow"], item["followUp"][locale]), "",
                        "%s: %s" % (words["lessons"], ", ".join(lesson_link(i) for i in item["lessons"])), ""]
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
