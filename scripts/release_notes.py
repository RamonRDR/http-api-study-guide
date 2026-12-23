"""Check v1.1.0 notes, version links, and released inventory in every locale."""
import json
import sys

from scripts.presentation import READMES, relative
from scripts.validate import ROOT

VERSION = "1.1.0"
UNRELEASED = {"en": "Unreleased", "pt-BR": "Não publicado", "es": "No publicado"}
NOTES = {
    "en": "docs/releases/v1.1.0.md",
    "pt-BR": "docs/releases/v1.1.0.pt-BR.md",
    "es": "docs/releases/v1.1.0.es.md",
}
TEXT = {
    "en": (
        ("Inventory", "Count"),
        ("Modules", "Published entries", "Lessons", "Practical projects", "Reference categories",
         "Reference entries", "Assessment entries", "Localized curriculum files", "Assessment records",
         "Quizzes", "Challenges", "Technical interview questions", "Mock interviews"),
        "Version", "Release notes", "Known limitations",
    ),
    "pt-BR": (
        ("Inventário", "Total"),
        ("Módulos", "Entradas publicadas", "Lições", "Projetos práticos", "Categorias de referência",
         "Itens da referência", "Entradas de avaliação", "Arquivos localizados do currículo", "Registros de avaliação",
         "Quizzes", "Desafios", "Perguntas de entrevista técnica", "Simulados"),
        "Versão", "Notas da release", "Limitações conhecidas",
    ),
    "es": (
        ("Inventario", "Total"),
        ("Módulos", "Entradas publicadas", "Lecciones", "Proyectos prácticos", "Categorías de referencia",
         "Elementos de referencia", "Entradas de evaluación", "Archivos localizados del currículo", "Registros de evaluación",
         "Quizzes", "Desafíos", "Preguntas de entrevista técnica", "Simulaciones"),
        "Versión", "Notas de la release", "Limitaciones conocidas",
    ),
}


def inventory(root):
    manifest = json.loads((root / "curriculum/manifest.json").read_text(encoding="utf-8"))
    assessments = json.loads((root / "curriculum/assessments.json").read_text(encoding="utf-8"))
    reference = json.loads((root / "reference/catalog.json").read_text(encoding="utf-8"))
    modules = manifest["modules"]
    entries = [
        entry for module in modules for entry in module["entries"] if entry["status"] == "published"
    ]
    categories = reference["categories"]
    assessment_totals = [
        sum(len(records) for records in assessments[kind].values())
        for kind in ("quizzes", "challenges", "questions", "mocks")
    ]
    return (
        len(modules), len(entries), sum(e["type"] == "lesson" for e in entries),
        sum(e["type"] == "project" for e in entries), len(categories),
        sum(len(c["entries"]) for c in categories), sum(e["type"] == "assessment" for e in entries),
        sum(len(e["localizedPaths"]) for e in entries), sum(assessment_totals), *assessment_totals,
    )


def inventory_table(root, locale):
    heading, labels, *_ = TEXT[locale]
    return "\n".join([
        f"| {heading[0]} | {heading[1]} |",
        "| --- | ---: |",
        *(f"| {label} | {count} |" for label, count in zip(labels, inventory(root), strict=True)),
    ])


def version_labels(locale):
    _, _, version, notes, _ = TEXT[locale]
    destination = relative(locale, NOTES[locale])
    return f"{version} {VERSION} · [{notes}]({destination})", f"[{notes}]({destination})"


def check_locale(root, locale, notes, readme, log):
    path = NOTES[locale]
    expected = inventory_table(root, locale)
    tables = [section for section in notes.strip().split("\n\n") if section.startswith("| ")]
    errors = []
    if tables != [expected]:
        errors.append(f"{path}: release inventory differs from the published catalogs")
    if not notes.startswith(f"# HTTP & API Study Guide {VERSION}\n"):
        errors.append(f"{path}: release heading differs")
    if f"## {TEXT[locale][4]}\n\n" not in notes:
        errors.append(f"{path}: known limitations section is missing")
    version_line, log_note = version_labels(locale)
    if readme.splitlines().count(version_line) != 1:
        errors.append(f"{READMES[locale]}: release version or localized notes link differs")
    lines = log.splitlines()
    # Only a localized section of unreleased changes may come before the release.
    start = 4
    if lines[4:5] == [f"## {UNRELEASED[locale]}"]:
        start = next((i for i in range(5, len(lines)) if lines[i].startswith("## ")), len(lines))
    if lines[start:start + 3] != [f"## {VERSION}", "", log_note]:
        errors.append(f"{locale}: changelog release section or localized notes link differs")
    return errors


def main():
    errors = []
    for locale, readme in READMES.items():
        log = readme.replace("README", "CHANGELOG")
        documents = [(ROOT / path).read_text(encoding="utf-8") for path in (NOTES[locale], readme, log)]
        errors.extend(check_locale(ROOT, locale, *documents))
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Release notes {VERSION}: {len(READMES)} locales; {len(errors)} errors.")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
