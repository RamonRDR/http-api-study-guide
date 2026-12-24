"""Verify the three guide README presentations and their curriculum tables."""
import json
from pathlib import Path
import posixpath
import re
import sys
from html import escape
from urllib.parse import quote

from scripts.validate import ROOT, safe_target

READMES = {
    "en": "README.md",
    "pt-BR": "docs/localized/README.pt-BR.md",
    "es": "docs/localized/README.es.md",
}
LANGUAGES = (
    ("English", "English (EN)"),
    ("Português", "Português do Brasil (PT-BR)"),
    ("Español", "Español (ES)"),
)
GUIDES = (
    ("study-python", "python-study-guide", "Python"),
    ("study-git", "git-study-guide", "Git"),
    ("study-sql", "sql-study-guide", "SQL"),
    ("study-terminal", "terminal-cli-study-guide", "Terminal"),
)
# Published after this guide, so their badges follow the current one.
LATER_GUIDES = (
    ("study-fastapi", "fastapi-study-guide", "FastAPI"),
    ("study-software-testing", "software-testing-study-guide", "Software Testing"),
)
CREATOR = (
    ("LinkedIn", "https://www.linkedin.com/in/ramon-e-rodriguez/", "0A66C2"),
    ("Portfolio", "https://ramonrodriguez.com.br/", "334155"),
    ("RDR Labs", "https://rdrlabs.com.br/", "0F766E"),
    ("GitHub", "https://github.com/RamonRDR", "24292F"),
)
GITHUB = "https://github.com/RamonRDR"
REPO = GITHUB + "/http-api-study-guide"
ACTIONS = REPO + "/actions/workflows/quality.yml"
# Verified main evidence for the static counts: the last successful push run on main.
RUN = "50693885827"
RUN_URL = f"{REPO}/actions/runs/{RUN}"
TREE = "0a23874a"
MAIN = "32b806b"
TESTS = 300
SUFFIX = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}
BADGE_SIZE = 'width="207" height="34"'
LABELS = {
    "en": {
        "slogan": "Study. Understand. Practice.",
        "banner": "Ramon Rodriguez Learning Hub, HTTP & API Study Guide. Violet request and response arrows "
                  "inside cyan code braces and hexagon, with an open book. Study. Understand. Practice.",
        "choose": "Choose your language", "available": "Available in 3 languages",
        "explore": "Explore Learning Hub", "study": "Study", "current": "Current guide",
        "related": "Related learning topics: HTTP &amp; API, Python, Git, SQL, Terminal, FastAPI and Software Testing",
        "creator": "Created and maintained by Ramon Rodriguez",
        "groups": ("Technology &amp; Continuous Integration", "Tools &amp; Dependencies", "Testing &amp; Execution",
                   "Documentation &amp; Repository Integrity", "Engineering &amp; Development"),
        "snapshot": "Verified quality snapshot: {run} on tree {tree}, main {main}, 2026-12-20 UTC. "
                    "Counts are snapshots, not live metrics. The Ubuntu and Windows jobs run the same {tests}-test suite; "
                    "do not sum them.",
        "table": ("ID", "Module", "First entry", "Entries"),
        "totals": ("Modules", "Published entries", "Projects", "Quizzes", "Challenges",
                   "Interview questions", "Mock interviews"),
    },
    "pt-BR": {
        "slogan": "Estude. Entenda. Pratique.",
        "banner": "Ramon Rodriguez Learning Hub, HTTP & API Study Guide. Setas violetas de requisição e resposta "
                  "dentro de chaves de código e hexágono cyan, com livro aberto. Estude. Entenda. Pratique.",
        "choose": "Escolha seu idioma", "available": "Disponível em 3 idiomas",
        "explore": "Explore o Learning Hub", "study": "Estude", "current": "Guia atual",
        "related": "Temas de estudo relacionados: HTTP &amp; API, Python, Git, SQL, Terminal, FastAPI e Software Testing",
        "creator": "Criado e mantido por Ramon Rodriguez",
        "groups": ("Tecnologia e integração contínua", "Ferramentas e dependências", "Testes e execução",
                   "Documentação e integridade do repositório", "Engenharia e desenvolvimento"),
        "snapshot": "Snapshot de qualidade verificado: {run} na árvore {tree}, main {main}, 20/12/2026 UTC. "
                    "Contagens são snapshots, não métricas ao vivo. Ubuntu e Windows executam a mesma suíte de "
                    "{tests} testes; não somar.",
        "table": ("ID", "Módulo", "Primeira entrada", "Entradas"),
        "totals": ("Módulos", "Entradas publicadas", "Projetos", "Quizzes", "Desafios",
                   "Perguntas técnicas", "Simulados"),
    },
    "es": {
        "slogan": "Estudia. Comprende. Practica.",
        "banner": "Ramon Rodriguez Learning Hub, HTTP & API Study Guide. Flechas violetas de solicitud y respuesta "
                  "dentro de llaves de código y hexágono cian, con un libro abierto. Estudia. Comprende. Practica.",
        "choose": "Elige tu idioma", "available": "Disponible en 3 idiomas",
        "explore": "Explora Learning Hub", "study": "Estudia", "current": "Guía actual",
        "related": "Temas de estudio relacionados: HTTP &amp; API, Python, Git, SQL, Terminal, FastAPI y Software Testing",
        "creator": "Creado y mantenido por Ramon Rodriguez",
        "groups": ("Tecnología e integración continua", "Herramientas y dependencias", "Pruebas y ejecución",
                   "Documentación e integridad del repositorio", "Ingeniería y desarrollo"),
        "snapshot": "Snapshot de calidad verificado: {run} en el árbol {tree}, main {main}, 20/12/2026 UTC. "
                    "Los conteos son snapshots, no métricas en vivo. Ubuntu y Windows ejecutan la misma suite de "
                    "{tests} pruebas; no sumarlas.",
        "table": ("ID", "Módulo", "Primera entrada", "Entradas"),
        "totals": ("Módulos", "Entradas publicadas", "Proyectos", "Quizzes", "Desafíos",
                   "Preguntas técnicas", "Simulaciones"),
    },
}
# Markdown link targets and HTML href/src attributes of the presentation.
TARGET = re.compile(r"\]\(([^)\s]+)\)|(?:href|src)=\"([^\"]+)\"")
HTTPS = re.compile(r"https://[^\s)\]\"]+")


def targets(text):
    return [markdown or attribute for markdown, attribute in TARGET.findall(text)]


def relative(locale, path):
    return posixpath.relpath(path, posixpath.dirname(READMES[locale]) or ".")


def shield(label, value, color):
    return f"https://img.shields.io/badge/{'-'.join(quote(part, safe='') for part in (label, value, color) if part)}"


def image(src, alt, size=""):
    return f'<img src="{src}" alt="{escape(alt)}"{" " + size if size else ""} />'


def link(href, inner, title=""):
    return f'<a href="{href}"{f" title={chr(34)}{escape(title)}{chr(34)}" if title else ""}>{inner}</a>'


def shield_badge(alt, label, value, color, href=None):
    badge = f'<img alt="{escape(alt)}" src="{shield(label, value, color)}" />'
    return link(href, badge) if href else badge


def group(title, badges):
    return (f'<p align="center"><strong>{title}</strong></p>', '<p align="center">',
            *(f"  {badge}" for badge in badges), "</p>")


def header(locale):
    text = LABELS[locale]
    assets = "docs/assets/learning-hub/"
    nav = " · ".join(
        f"[{label}]({relative(locale, path)})" for (label, _), path in zip(LANGUAGES, READMES.values())
    )
    languages = [
        "  " + link(relative(locale, path), image(
            relative(locale, f"docs/assets/language-badges/language-{code.lower()}-v2.svg"), alt, BADGE_SIZE))
        for (_, alt), (code, path) in zip(LANGUAGES, READMES.items())
    ]
    hub_link = f"{GITHUB}/learning-hub/blob/main/{READMES[locale]}"
    guides, later = ([
        "  " + link(f"{GITHUB}/{repo}/blob/main/{READMES[locale]}", image(
            relative(locale, f"{assets}{prefix}-{locale.lower()}.svg"), f"{text['study']} {name}", BADGE_SIZE))
        for prefix, repo, name in group_guides
    ] for group_guides in (GUIDES, LATER_GUIDES))
    guides.append("  " + link(relative(locale, READMES[locale]), image(
        relative(locale, f"{assets}study-http-api-{locale.lower()}.svg"),
        f"{text['study']} HTTP & API ({text['current']})", BADGE_SIZE), text["current"]))
    guides.extend(later)
    guides.append(f"  <br/><sub>{text['current']}: HTTP &amp; API</sub>")
    creators = ["  " + shield_badge(label, label, "", color, url) for label, url, color in CREATOR]
    run = link(RUN_URL, f"GitHub Actions run {RUN}")
    groups = (
        (
            shield_badge("HTTP REST", "HTTP", "REST", "5B21B6", relative(locale, "curriculum/manifest.json")),
            shield_badge("OpenAPI 3.1", "OpenAPI", "3.1", "176B87", relative(locale, "practice-api/openapi.json")),
            shield_badge("Platforms Ubuntu · Windows", "Platforms", "Ubuntu · Windows", "334155"),
            shield_badge("License MIT", "License", "MIT", "2E7D32", relative(locale, "LICENSE")),
            link(ACTIONS, f'<img alt="GitHub Actions Quality" src="{ACTIONS}/badge.svg?branch=main" />'),
        ),
        (
            shield_badge("Python 3.12 stdlib QA", "Python", "3.12 stdlib QA", "3776AB",
                         relative(locale, ".github/workflows/quality.yml")),
            shield_badge("curl loopback", "curl", "loopback", "176B87",
                         relative(locale, "scripts/practice_api_smoke.py")),
            shield_badge("No third-party API", "Third--party API", "none", "334155"),
        ),
        tuple(shield_badge(f"{system} {TESTS} PASS", system, f"{TESTS} PASS", "2E7D32", RUN_URL)
              for system in ("Ubuntu", "Windows")),
        (
            shield_badge("Documentation EN · PT-BR · ES", "Documentation", "EN · PT--BR · ES", "176B87",
                         relative(locale, "scripts/curriculum_qa.py")),
            shield_badge("Curriculum QA PASS", "Curriculum QA", "PASS", "2E7D32", RUN_URL),
            shield_badge("Learning Hub contract PASS", "Learning Hub contract", "PASS", "2E7D32", RUN_URL),
            shield_badge("Visual assets PASS", "Visual assets", "PASS", "2E7D32", RUN_URL),
        ),
        (
            shield_badge("Practical projects 8", "Practical projects", "8", "5B21B6",
                         relative(locale, "projects/inventory-api-explorer/README.md")),
            shield_badge("SDD Specifications", "SDD", "Specifications", "5B21B6",
                         relative(locale, "docs/specs/project-foundation/specification.md")),
            shield_badge("Reference entries 100", "Reference entries", "100", "5B21B6",
                         relative(locale, "reference/methods/README.md")),
        ),
    )
    technical = []
    for index, (title, badges) in enumerate(zip(text["groups"], groups)):
        if index:
            technical += ["", "<hr />", ""]
        technical += group(title, badges)
    snapshot = text["snapshot"].format(run=run, tree=TREE, main=MAIN, tests=TESTS)
    return "\n".join((
        "# HTTP & API Study Guide", "", nav, "", '<div align="center">', "",
        f"### {text['slogan']}", "",
        image(relative(locale, assets + "banner.png"), text["banner"], 'width="100%"'), "",
        f'<p align="center"><strong>{text["choose"]}</strong><br/><sub>{text["available"]}</sub></p>',
        '<p align="center">', *languages, "</p>", "",
        "<!-- learning-hub:start -->",
        f'<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>{text["slogan"]}</sub></p>',
        '<p align="center">' + link(hub_link, image(
            relative(locale, f"{assets}badge-{locale.lower()}.svg"), text["explore"], BADGE_SIZE)) + "</p>",
        '<p align="center">', *guides, "</p>",
        '<p align="center">' + link(relative(
            locale, f"docs/specs/learning-hub-foundation/related-guides{SUFFIX[locale]}.md"), text["related"]) + "</p>",
        "<!-- learning-hub:end -->", "",
        f'<p align="center"><sub>{text["creator"]}</sub></p>',
        '<p align="center">', *creators, "</p>", "",
        "<hr />", "",
        "<!-- technical-badges:start -->", *technical, "",
        f"<sub>{snapshot}</sub>",
        "<!-- technical-badges:end -->", "",
        "</div>",
    ))


def curriculum(root, locale):
    """The centered roadmap table and the inventory totals line."""
    manifest = json.loads((root / "curriculum/manifest.json").read_text(encoding="utf-8"))
    bank = json.loads((root / "curriculum/assessments.json").read_text(encoding="utf-8"))
    columns = LABELS[locale]["table"]
    modules = manifest["modules"]
    rows = []
    for module in modules:
        first = module["entries"][0]
        rows.append(
            f'  <tr><td>{module["id"]}</td><td>{escape(module["titles"][locale])}</td>'
            f'<td>{link(relative(locale, first["localizedPaths"][locale]), escape(first["titles"][locale]))}</td>'
            f'<td align="right">{len(module["entries"])}</td></tr>'
        )
    published = [e for module in modules for e in module["entries"] if e["status"] == "published"]
    totals = (
        len(modules), len(published), sum(e["type"] == "project" for e in published),
        *(sum(len(records) for records in bank[kind].values())
          for kind in ("quizzes", "challenges", "questions", "mocks")),
    )
    head = "".join(f'<th scope="col">{column}</th>' for column in columns)
    return "\n".join((
        '<table align="center">', f"<thead><tr>{head}</tr></thead>", "<tbody>", *rows, "</tbody>",
        "</table>", "",
        " · ".join(f"{label}: {total}" for label, total in zip(LABELS[locale]["totals"], totals)),
    ))


def html_lines(path, text, root=None):
    """Line numbers of the exact generated header and roadmap, the only HTML a README may hold."""
    for locale, name in READMES.items():
        if path != name:
            continue
        expected, lines = header(locale), set()
        if text.startswith(expected + "\n\n"):
            lines.update(range(1, expected.count("\n") + 2))
        table = curriculum(Path(root) if root else ROOT, locale)
        if text.count(table) == 1:
            first = text[:text.index(table)].count("\n") + 1
            lines.update(range(first, first + table.count("\n") + 1))
        return lines
    return set()


def allowed_urls(path):
    """Allowed presentation URLs for this README only."""
    for locale, name in READMES.items():
        if path == name:
            return set(HTTPS.findall(header(locale)))
    return set()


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
    if targets(text).count(current_badge) != 1:
        errors.append(f"{name}: current guide badge must appear once")
    roadmap = curriculum(root, locale)
    if text.count(roadmap) != 1:
        errors.append(f"{name}: roadmap titles, links or counts differ")
    for target in targets(text):
        if target.startswith("https://"):
            continue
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
