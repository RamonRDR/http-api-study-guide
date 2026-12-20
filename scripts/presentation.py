"""Verify the three guide README presentations and their curriculum tables."""
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import quote

from scripts.validate import ROOT, safe_target

READMES = {
    "en": "README.md",
    "pt-BR": "docs/localized/README.pt-BR.md",
    "es": "docs/localized/README.es.md",
}
LANGUAGES = ("English", "Português", "Español")
CENTERED_CONTAINER = ('<div align="center">', "</div>")
GUIDES = (
    ("badge", "learning-hub", "Learning Hub"),
    ("study-python", "python-study-guide", "Python"),
    ("study-git", "git-study-guide", "Git"),
    ("study-sql", "sql-study-guide", "SQL"),
    ("study-terminal", "terminal-cli-study-guide", "Terminal"),
    ("study-http-api", None, "HTTP & API"),
)
CREATOR = (
    ("LinkedIn", "https://www.linkedin.com/in/ramon-e-rodriguez/", "0A66C2"),
    ("Portfolio", "https://ramonrodriguez.com.br/", "334155"),
    ("RDR Labs", "https://rdrlabs.com.br/", "0F766E"),
    ("GitHub", "https://github.com/RamonRDR", "24292F"),
)
GITHUB = "https://github.com/RamonRDR"
REPO = GITHUB + "/http-api-study-guide"
RUN = "50500183213"
TREE = "1f861f787b57fe15b0a116e90ceeaef1fe0c4409"
ACTIONS = REPO + "/actions/workflows/quality.yml"
LABELS = {
    "en": (
        "HTTP & API Study Guide banner with violet request and response arrows",
        "Explore", "Study", "Created and maintained by Ramon Rodriguez",
        "Technology and platforms", "Continuous integration", "Documentation and license",
        "Quality snapshot", "same 287 tests per system, Ubuntu, Windows and macOS",
        "Module", "First entry", "Entries",
        "Modules", "Published entries", "Projects", "Quizzes", "Challenges", "Interview questions", "Mock interviews",
    ),
    "pt-BR": (
        "Banner do HTTP & API Study Guide com setas violetas de requisição e resposta",
        "Explore o", "Estude", "Criado e mantido por Ramon Rodriguez",
        "Tecnologia e plataformas", "Integração contínua", "Documentação e licença",
        "Retrato da qualidade", "mesmos 287 testes por sistema, Ubuntu, Windows e macOS",
        "Módulo", "Primeira entrada", "Entradas",
        "Módulos", "Entradas publicadas", "Projetos", "Quizzes", "Desafios", "Perguntas técnicas", "Simulados",
    ),
    "es": (
        "Banner de HTTP & API Study Guide con flechas violetas de solicitud y respuesta",
        "Explora", "Estudia", "Creado y mantenido por Ramon Rodriguez",
        "Tecnología y plataformas", "Integración continua", "Documentación y licencia",
        "Resumen de calidad", "mismas 287 pruebas por sistema, Ubuntu, Windows y macOS",
        "Módulo", "Primera entrada", "Entradas",
        "Módulos", "Entradas publicadas", "Proyectos", "Quizzes", "Desafíos", "Preguntas técnicas", "Simulaciones",
    ),
}
TARGET = re.compile(r"\]\(([^)\s]+)\)")
HTTPS = re.compile(r"https://[^\s)\]]+")


def relative(locale, path):
    return posixpath.relpath(path, posixpath.dirname(READMES[locale]) or ".")


def badge(label, image, destination):
    return f"[![{label}]({image})]({destination})"


def shield(label, value, color):
    return f"https://img.shields.io/badge/{'-'.join(quote(part, safe='') for part in (label, value, color) if part)}"


def header(locale):
    alt, explore, study, creator, tech, ci, docs, snapshot, tests, *_ = LABELS[locale]
    nav = " · ".join(
        f"[{label}]({relative(locale, path)})" for label, path in zip(LANGUAGES, READMES.values())
    )
    assets = "docs/assets/learning-hub/"
    languages = [
        badge(label, relative(locale, f"docs/assets/language-badges/language-{code.lower()}-v2.svg"),
              relative(locale, path))
        for label, (code, path) in zip(LANGUAGES, READMES.items())
    ]
    hub = [
        badge(f"{explore if prefix == 'badge' else study} {name}",
              relative(locale, f"{assets}{prefix}-{locale.lower()}.svg"),
              f"{GITHUB}/{repo}/blob/main/{READMES[locale]}" if repo else relative(locale, READMES[locale]))
        for prefix, repo, name in GUIDES
    ]
    creator_links = [
        badge(label, shield(label, "", color), url) for label, url, color in CREATOR
    ]
    technical = [
        f"**{tech}**",
        " ".join((
            badge("HTTP and REST", shield("HTTP", "REST", "5B21B6"),
                  relative(locale, "curriculum/manifest.json")),
            badge("OpenAPI 3.1", shield("OpenAPI", "3.1", "176B87"),
                  relative(locale, "practice-api/openapi.json")),
            badge("Ubuntu, Windows, macOS", shield("CI", "Ubuntu/Windows/macOS", "334155"),
                  ACTIONS),
        )),
        f"**{ci}**",
        " ".join((
            badge("Repository Quality", f"{ACTIONS}/badge.svg?branch=main", ACTIONS),
            badge("Python 3.12 stdlib QA", shield("Python", "3.12 stdlib QA", "3776AB"),
                  relative(locale, ".github/workflows/quality.yml")),
            badge("curl loopback", shield("curl", "loopback", "176B87"),
                  relative(locale, "scripts/practice_api_smoke.py")),
        )),
        f"**{docs}**",
        " ".join((
            badge("EN, PT-BR, ES", shield("Docs", "EN / PT--BR / ES", "176B87"),
                  relative(locale, "scripts/curriculum_qa.py")),
            badge("MIT", shield("License", "MIT", "2E7D32"), relative(locale, "LICENSE")),
        )),
    ]
    return "\n".join((
        "# HTTP & API Study Guide", "", nav, "", CENTERED_CONTAINER[0], "",
        f"![{alt}]({relative(locale, assets + 'banner.png')})", "",
        " ".join(languages), "",
        "## Ramon Rodriguez Learning Hub", "", " ".join(hub), "",
        creator, "", " ".join(creator_links), "",
        *technical[0:2], "", *technical[2:4], "", *technical[4:6], "",
        f"{snapshot} · [GitHub Actions {RUN}]({REPO}/actions/runs/{RUN}) · tree `{TREE}` · {tests}.",
        "", CENTERED_CONTAINER[1],
    ))


def centered_container_lines(path, text):
    """Return the two exact wrapper lines of a recognized README header."""
    for locale, name in READMES.items():
        if path == name:
            expected = header(locale)
            if text.startswith(expected + "\n\n"):
                return tuple(
                    number for number, line in enumerate(expected.splitlines(), 1)
                    if line in CENTERED_CONTAINER
                )
            break
    return ()


def allowed_urls(path):
    """Allowed presentation URLs for this README only."""
    for locale, name in READMES.items():
        if path == name:
            return set(HTTPS.findall(header(locale)))
    return set()


def curriculum(root, locale):
    manifest = json.loads((root / "curriculum/manifest.json").read_text(encoding="utf-8"))
    bank = json.loads((root / "curriculum/assessments.json").read_text(encoding="utf-8"))
    module_label, first_label, count_label = LABELS[locale][9:12]
    rows = [f"| ID | {module_label} | {first_label} | {count_label} |", "| --- | --- | --- | ---: |"]
    modules = manifest["modules"]
    published = [e for module in modules for e in module["entries"] if e["status"] == "published"]
    for module in modules:
        first = module["entries"][0]
        entry_link = relative(locale, first["localizedPaths"][locale])
        rows.append(
            f"| {module['id']} | {module['titles'][locale]} | "
            f"[{first['titles'][locale]}]({entry_link}) | {len(module['entries'])} |"
        )
    totals = (
        len(modules), len(published), sum(e["type"] == "project" for e in published),
        *(sum(len(records) for records in bank[kind].values())
          for kind in ("quizzes", "challenges", "questions", "mocks")),
    )
    rows.extend(("", " · ".join(f"{label}: {total}" for label, total in zip(LABELS[locale][12:], totals))))
    return "\n".join(rows)


def check_readme(root, locale, text):
    name = READMES[locale]
    expected = header(locale)
    errors = []
    if not text.startswith(expected + "\n\n"):
        errors.append(f"{name}: presentation header differs")
    found_urls, expected_urls = HTTPS.findall(text), HTTPS.findall(expected)
    for url in sorted(set(expected_urls)):
        if found_urls.count(url) != expected_urls.count(url):
            errors.append(f"{name}: presentation URL count differs for {url}")
    current_badge = relative(locale, f"docs/assets/learning-hub/study-http-api-{locale.lower()}.svg")
    if TARGET.findall(text).count(current_badge) != 1:
        errors.append(f"{name}: current guide badge must appear once")
    roadmap = curriculum(root, locale)
    if text.count(roadmap) != 1:
        errors.append(f"{name}: roadmap titles, links or counts differ")
    for target in TARGET.findall(text):
        if not safe_target(root, root / name, target):
            errors.append(f"{name}: invalid local presentation reference {target}")
    return errors


def main():
    errors = []
    for locale, path in READMES.items():
        errors.extend(check_readme(ROOT, locale, (ROOT / path).read_text(encoding="utf-8")))
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Repository presentation: {len(READMES)} README files; {len(errors)} errors.")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
