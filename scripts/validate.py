"""Bootstrap checks only; no execution of learner content."""
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ROOT_DOCS = ("README", "AGENTS", "AUTHORS", "CHANGELOG", "CODE_OF_CONDUCT",
             "CONTRIBUTING", "SECURITY", "SUPPORT")
SPEC_DOCS = ("constitution", "specification", "implementation-plan",
             "tasks", "acceptance-criteria", "audit")
LOCALES = (".pt-BR", ".es")
ADR_SLUGS = (
    "independent-guide", "localization", "http-client-compatibility",
    "safe-execution", "practice-api-reference", "assessment-model",
    "integration-contract", "runtime-boundaries", "repository-governance",
)
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\s]+)\)")
# Narrow heuristics, not an exhaustive secret scanner.
SECRET = re.compile(
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    r"|(?:ghp_|github_pat_)[A-Za-z0-9_]{30,}"
    r"|AKIA[A-Z0-9]{16}"
)
PRIVATE_DRIVE = re.compile(r"https://(?:drive|docs)\.google\.com/")

def required_groups():
    for name in ROOT_DOCS:
        yield [name + ".md"] + ["docs/localized/" + name + s + ".md" for s in LOCALES]
    for base in ["docs/roadmap", "docs/adr/README"] + [
        "docs/specs/project-foundation/" + n for n in SPEC_DOCS
    ] + ["docs/specs/project-foundation/contracts/README",
         "docs/specs/getting-started/README",
         "docs/specs/http-messages-methods/README",
         "docs/specs/status-codes-errors/README",
         "docs/specs/json-data-formats/README",
         "docs/specs/rest-api-design/README",
         "docs/specs/auth-security/README",
         "docs/specs/caching-reliability/README",
         "docs/specs/clients-contracts/README",
         "docs/specs/practical-projects/README",
         "docs/specs/http-api-reference/README",
         "docs/specs/quizzes-challenges/README",
         "docs/specs/technical-interviews/README",
         "docs/specs/mock-interviews/README",
         "docs/specs/learning-hub-foundation/README",
         "docs/specs/learning-hub-foundation/integration-contract",
         "docs/specs/learning-hub-foundation/related-guides",
         "docs/specs/curriculum-final-qa/README"] + [
        "docs/adr/" + str(i).zfill(4) + "-" + n
         for i, n in enumerate(ADR_SLUGS, 1)]:
        yield [base + ".md"] + [base + s + ".md" for s in LOCALES]

REGULAR_MODES = {"100644", "100755"}
REQUIRED_FILES = ("LICENSE", ".gitignore", ".gitattributes", ".editorconfig",
                  ".github/pull_request_template.md", ".github/workflows/quality.yml",
                  "scripts/http_smoke.py", "scripts/validate_curriculum.py",
                  "scripts/practice_api_smoke.py", "scripts/m00_smoke.py", "scripts/lesson_smoke.py", "scripts/m01_smoke.py", "scripts/m02_smoke.py", "scripts/m03_smoke.py", "scripts/m04_smoke.py", "scripts/m05_smoke.py", "scripts/m06_smoke.py", "scripts/m07_smoke.py", "scripts/m08_smoke.py", "scripts/m09_smoke.py", "scripts/reference.py", "reference/catalog.json", "scripts/m10_smoke.py", "scripts/assessments.py", "curriculum/assessments.json", "scripts/learning_hub_consumer.py", "scripts/curriculum_qa.py", "schemas/revision-lock.schema.json", "tests/fixtures/learning-hub/reference-lock.json", "practice-api/inventory_api.py",
                  "practice-api/openapi.json", "practice-api/contract_check.py",
                  "practice-api/data/inventory.json", "curriculum/manifest.json",
                  "schemas/curriculum-manifest.schema.json")


def confined_regular(root, relative):
    """Preflight a Git-style path without reading file contents."""
    if not relative or "\\" in relative or ":" in relative:
        return False
    parts = relative.split("/")
    if any(part in ("", ".", "..") for part in parts):
        return False
    if PurePosixPath(relative).is_absolute():
        return False
    candidate = root
    try:
        for index, part in enumerate(parts):
            candidate = candidate / part
            info = candidate.lstat()
            # Reject symlinks and Windows junctions at every component,
            # even when their targets happen to be within the repository.
            if stat.S_ISLNK(info.st_mode):
                return False
            if getattr(candidate, "is_junction", lambda: False)():
                return False
            if index < len(parts) - 1:
                if not stat.S_ISDIR(info.st_mode):
                    return False
            elif not stat.S_ISREG(info.st_mode):
                return False
        return candidate.resolve(strict=True).is_relative_to(root.resolve(strict=True))
    except (OSError, RuntimeError, ValueError):
        return False


def tracked_regular_files(root):
    """Reject unexpected index modes/stages before any content access.

    Git mode is authoritative for symlinks even on a Windows checkout
    where core.symlinks=false materializes the link as a regular file.
    """
    result = subprocess.run(["git", "ls-files", "--stage", "-z"], cwd=root,
                            check=True, capture_output=True)
    paths = {}
    errors = []
    seen = set()
    for entry in filter(None, result.stdout.split(b"\0")):
        try:
            header, raw_path = entry.split(b"\t", 1)
            mode, _oid, stage = header.decode("ascii").split()
            relative = raw_path.decode("utf-8")
        except (UnicodeError, ValueError):
            errors.append("invalid Git index entry")
            continue
        if relative in seen or stage != "0":
            errors.append("unmerged or duplicate Git entry: " + relative)
        seen.add(relative)
        if mode not in REGULAR_MODES:
            errors.append("unsupported Git mode " + mode + ": " + relative)
        if not confined_regular(root, relative):
            errors.append("unsafe or missing tracked file: " + relative)
        else:
            paths[relative] = root / relative
    return paths, errors


def safe_target(root, source, target):
    try:
        parsed = urlsplit(target)
        if parsed.scheme in ("https", "http", "mailto"):
            return True  # external availability not checked
        if parsed.scheme or parsed.netloc:
            return False
        path = unquote(parsed.path)
        if not path:
            return True  # anchors not checked at bootstrap
        if path.startswith("/") or "\\" in path or ":" in path:
            return False
        root = root.resolve(strict=True)
        candidate = source.parent.resolve(strict=True)
        if not candidate.is_relative_to(root):
            return False
        # Walk before normalizing '..', so a symlink component cannot be
        # hidden by lexical path normalization.
        for part in path.split("/"):
            if part in ("", "."):
                continue
            if part == "..":
                if not candidate.is_dir():
                    return False
                candidate = candidate.parent
                if not candidate.is_relative_to(root):
                    return False
                continue
            if not candidate.is_dir():
                return False
            candidate = candidate / part
            info = candidate.lstat()
            if stat.S_ISLNK(info.st_mode) or getattr(candidate, "is_junction", lambda: False)():
                return False
        return confined_regular(root, candidate.relative_to(root).as_posix())
    except (OSError, RuntimeError, ValueError):
        return False


def validate(root=ROOT):
    root = root.resolve(strict=True)
    paths, errors = tracked_regular_files(root)
    groups = list(required_groups())
    for group in groups:
        for relative in group:
            if relative not in paths:
                errors.append("missing tracked locale: " + relative)
    for relative in REQUIRED_FILES:
        if relative not in paths:
            errors.append("missing tracked file: " + relative)

    # Fail closed: no document, license, or other tracked content is read
    # until the entire tracked inventory passes the preflight.
    if errors:
        return errors, 0

    markdown = sorted(relative for relative in paths if relative.endswith(".md"))
    contents = {}
    for relative, path in paths.items():
        try:
            contents[relative] = path.read_text(encoding="utf-8")
        except UnicodeError:
            if relative.endswith(".md") or relative in REQUIRED_FILES:
                errors.append("invalid UTF-8: " + relative)
            continue  # other binary content not examined
        except OSError:
            errors.append("unable to read tracked file: " + relative)

    for group in groups:
        for relative in group:
            if relative not in contents:
                continue
            path = paths[relative]
            content = contents[relative]
            if not content.startswith("# ") or not content.strip():
                errors.append("missing heading: " + relative)
            destinations = set()
            for target in LINK.findall(content):
                try:
                    parsed = urlsplit(target)
                    if not parsed.scheme and parsed.path and safe_target(root, path, target):
                        destinations.add((path.parent / unquote(parsed.path)).resolve())
                except (OSError, RuntimeError, ValueError):
                    continue
            for sibling in group:
                if paths[sibling].resolve() not in destinations:
                    errors.append("missing locale link: " + relative + " -> " + sibling)

    if "LICENSE" in contents and not contents["LICENSE"].startswith("MIT License"):
        errors.append("expected MIT license")
    for relative in markdown:
        content = contents.get(relative, "")
        for target in LINK.findall(content):
            if not safe_target(root, paths[relative], target):
                errors.append("invalid local link: " + relative + " -> " + target)
        if PRIVATE_DRIVE.search(content):
            errors.append("private Drive link: " + relative)
    for relative, content in contents.items():
        if SECRET.search(content):
            errors.append("possible secret: " + relative)
    return errors, len(markdown)


if __name__ == "__main__":
    problems, count = validate()
    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"Bootstrap: {count} Markdown files checked; {len(problems)} errors.")
    raise SystemExit(bool(problems))
