"""Render the M09 reference pages from the canonical catalog, or check them.

reference/catalog.json is the single source of the reference: each category
lists its entries with intent, syntax, effect and client differences in the
three locales, and an optional example command with the status the Practice
API returns. The Markdown pages under reference/ are generated from it and
must match it exactly; the curriculum validator enforces that.

    python -m scripts.reference --write   regenerate the pages
    python -m scripts.reference           check them (exit 1 on a difference)
"""
import json
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = "reference/catalog.json"
MANIFEST = "curriculum/manifest.json"
LOCALES = ("en", "pt-BR", "es")
LANG_LABEL = {"en": "English", "pt-BR": "Português", "es": "Español"}
GUIDE = {"en": "README.md", "pt-BR": "docs/localized/README.pt-BR.md", "es": "docs/localized/README.es.md"}
NAV = {"en": ("Guide", "Previous", "Next"), "pt-BR": ("Guia", "Anterior", "Próxima"),
       "es": ("Guía", "Anterior", "Siguiente")}
SECTIONS = {"en": ("Objective", "How to read this page", "Entries", "Navigation"),
            "pt-BR": ("Objetivo", "Como ler esta página", "Entradas", "Navegação"),
            "es": ("Objetivo", "Cómo leer esta página", "Entradas", "Navegación")}
FIELDS = {"en": ("Intent", "Syntax", "Effect", "Client differences", "Example on the Practice API, status"),
          "pt-BR": ("Intenção", "Sintaxe", "Efeito", "Diferenças entre clientes", "Exemplo na Practice API, status"),
          "es": ("Intención", "Sintaxis", "Efecto", "Diferencias entre clientes", "Ejemplo en la Practice API, estado")}
INTRO = {
    "en": "Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.",
    "pt-BR": "Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.",
    "es": "Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.",
}
TEXT_FIELDS = ("intent", "effect", "clients")
LOOPBACK = "http://127.0.0.1:8080/"
FILE_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
FILE_REF = re.compile(r"@([A-Za-z0-9._-]+)")
FILES_LINE = {"en": "Create %s in the current folder with this content:",
              "pt-BR": "Crie %s na pasta atual com este conteúdo:",
              "es": "Crea %s en la carpeta actual con este contenido:"}
# Examples reach only the local Practice API; localhost appears only as a CORS Origin value.
FOREIGN_URL = re.compile(r"(?i)\b[a-z][a-z0-9+.-]*://(?!127\.0\.0\.1:8080/|localhost:[0-9]+')")
# Catalog text is plain prose: no Markdown or HTML control characters, no character references.
UNSAFE = re.compile(r"[<>`*\[\]\\|]|&#?[A-Za-z0-9]+;")


def catalog_errors(catalog, manifest):
    """Check the catalog against the manifest's reference categories."""
    categories = {e["id"]: e for m in manifest["modules"] for e in m["entries"] if e["type"] == "reference-category"}
    listed = catalog.get("categories") if isinstance(catalog, dict) else None
    if (not isinstance(listed, list) or set(catalog) != {"categories"}
            or not all(isinstance(c, dict) and set(c) == {"id", "entries"} and isinstance(c["entries"], list)
                       and all(isinstance(i, dict) for i in c["entries"]) for c in listed)):
        return ["catalog must be {\"categories\": [{\"id\", \"entries\": [objects]}]}"]
    errors = []
    if [c["id"] for c in listed] != list(categories):
        errors.append("catalog categories differ from the manifest")
    for category in listed:
        cid = category["id"]
        entry = categories.get(cid)
        items = category["entries"]
        if entry is not None and len(items) != entry["targetOperations"]:
            errors.append("%s: %d entries, target %d" % (cid, len(items), entry["targetOperations"]))
        names = [item.get("name") for item in items]
        if len(set(names)) != len(names):
            errors.append(cid + ": duplicate entry name")
        for item in items:
            unknown = set(item) - {"name", "syntax", "example"} - set(TEXT_FIELDS)
            if unknown:
                errors.append("%s: unknown entry fields %s" % (cid, sorted(unknown)))
            name = item.get("name")
            if not isinstance(name, str) or not name or UNSAFE.search(name):
                errors.append("%s: invalid entry name %r" % (cid, name))
            syntax = item.get("syntax")
            if not isinstance(syntax, str) or not syntax.strip() or re.search(r"[`\r\n]", syntax):
                errors.append("%s %s: syntax must be one line without backticks" % (cid, name))
            for field in TEXT_FIELDS:
                texts = item.get(field, {})
                for locale in LOCALES:
                    text = texts.get(locale) if isinstance(texts, dict) else None
                    if not isinstance(text, str) or not text.strip() or UNSAFE.search(text) or re.search(r"[\r\n]", text):
                        errors.append("%s %s: %s.%s missing or not plain prose" % (cid, name, field, locale))
            if "example" in item:
                example = item["example"]
                command = example.get("command") if isinstance(example, dict) else None
                if (not isinstance(command, str) or set(example) - {"files"} != {"command", "status"}
                        or file_errors(command, example)
                        or not command.startswith("curl ") or re.search(r"[\r\n]", command)
                        or LOOPBACK not in command or FOREIGN_URL.search(command)
                        or type(example["status"]) is not int):
                    errors.append("%s %s: invalid example" % (cid, name))
    return errors


def file_errors(command, example):
    """Every @name in an example command needs a declared one-line text file, and nothing else is declared."""
    files = example.get("files", {})
    if not isinstance(files, dict) or ("files" in example and not files):
        return True
    named = set(FILE_REF.findall(command))
    return (set(files) != named or not all(
        isinstance(name, str) and FILE_NAME.fullmatch(name) and isinstance(text, str) and text.endswith("\n")
        and text.count("\n") == 1 and text.strip() and not UNSAFE.search(text) and "\r" not in text
        for name, text in files.items()))


def render(entry, category, locale, previous, following):
    """Return the Markdown page of one category in one locale."""
    path = entry["localizedPaths"][locale]
    folder = posixpath.dirname(path)

    def rel(target):
        return posixpath.relpath(target, folder)

    names = SECTIONS[locale]
    labels = FIELDS[locale]
    out = ["# " + entry["titles"][locale], "",
           " · ".join("[%s](%s)" % (LANG_LABEL[loc], rel(entry["localizedPaths"][loc])) for loc in LOCALES), "",
           "## " + names[0], ""] + entry["objectives"][locale] + ["", "## " + names[1], "", INTRO[locale], "",
                                                                  "## " + names[2], ""]
    for item in category["entries"]:
        out += ["### " + item["name"], "",
                "%s: %s" % (labels[0], item["intent"][locale]), "",
                "%s: `%s`" % (labels[1], item["syntax"]), "",
                "%s: %s" % (labels[2], item["effect"][locale]), "",
                "%s: %s" % (labels[3], item["clients"][locale]), ""]
        if item.get("example"):
            out += ["%s %d:" % (labels[4], item["example"]["status"]), ""]
            for name, text in sorted(item["example"].get("files", {}).items()):
                out += [FILES_LINE[locale] % name, "", "```text", text.rstrip("\n"), "```", ""]
            out += ["```bash", item["example"]["command"], "```", ""]
    nav = ["[%s](%s)" % (NAV[locale][0], rel(GUIDE[locale]))]
    if previous:
        nav.append("[%s: %s](%s)" % (NAV[locale][1], previous["titles"][locale], rel(previous["localizedPaths"][locale])))
    if following:
        nav.append("[%s: %s](%s)" % (NAV[locale][2], following["titles"][locale], rel(following["localizedPaths"][locale])))
    out += ["## " + names[3], "", " · ".join(nav), ""]
    return "\n".join(out)


def pages(catalog, manifest):
    """Yield (path, expected Markdown) for every published reference category."""
    entries = [e for m in manifest["modules"] for e in m["entries"] if e["type"] == "reference-category"]
    by_id = {c["id"]: c for c in catalog.get("categories", [])}
    for index, entry in enumerate(entries):
        if entry["status"] != "published" or entry["id"] not in by_id:
            continue
        previous = entries[index - 1] if index else None
        following = entries[index + 1] if index + 1 < len(entries) else None
        for locale in LOCALES:
            yield entry["localizedPaths"][locale], render(entry, by_id[entry["id"]], locale, previous, following)


def reference_errors(catalog, manifest, contents):
    """Errors for the catalog and for every published page that differs from its rendering."""
    errors = catalog_errors(catalog, manifest)
    if errors:
        return errors
    for path, expected in pages(catalog, manifest):
        if contents.get(path) != expected:
            errors.append(path + ": reference page differs from reference/catalog.json (run python -m scripts.reference --write)")
    return errors


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    catalog = json.loads((ROOT / CATALOG).read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
    errors = catalog_errors(catalog, manifest)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if "--write" in argv:
        count = 0
        for path, text in pages(catalog, manifest):
            target = ROOT / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8", newline="\n")
            count += 1
        print("Reference: wrote %d pages." % count)
        return 0
    contents = {}
    for path, _ in pages(catalog, manifest):
        target = ROOT / path
        contents[path] = target.read_text(encoding="utf-8") if target.is_file() else None
    errors = reference_errors(catalog, manifest, contents)
    for error in errors:
        print(error, file=sys.stderr)
    total = sum(len(c["entries"]) for c in catalog["categories"])
    print("Reference: %d categories; %d entries; %d errors." % (len(catalog["categories"]), total, len(errors)))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
