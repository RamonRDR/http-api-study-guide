import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m08_smoke
from scripts.lesson_smoke import normalized, parse_curl
from scripts.practice_api_smoke import load_api, urllib_call

ROOT = Path(__file__).resolve().parent.parent
LOCALES = ("en", "pt-BR", "es")
FENCE = re.compile(r"^```([a-z]*)\n(.*?)^```$", re.M | re.S)
NAMES = ("Allow", "Location", "ETag", "Retry-After", "Idempotent-Replayed", "Content-Length")


def entries():
    manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
    return manifest["modules"][8]["entries"]


def text(entry, locale):
    return (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")


def fences(entry, locale, kind=None):
    return [body for lang, body in FENCE.findall(text(entry, locale)) if kind is None or lang == kind]


def solution(entry, locale):
    path = ROOT / entry["localizedPaths"][locale]
    return (path.parent / "solution" / path.name).read_text(encoding="utf-8")


# Corrected requests that only the triage solution shows, in order, with their status.
EXTRA = {
    "m08.status-error-triage": (
        ("curl -i -H 'Content-Type: application/json' -d '{\"sku\":\"TOL-003\",\"name\":\"Cable crimper\","
         "\"category\":\"tools\",\"priceCents\":2990,\"quantity\":25}' http://127.0.0.1:8080/products", 201),
        ("curl -i -X PATCH -H 'Content-Type: application/json' -d '{\"quantity\":1}' "
         "http://127.0.0.1:8080/products/1", 200),
        ("curl -i -X PUT -H 'Content-Type: application/json' -d '{\"sku\":\"CBL-001\",\"name\":\"USB-C cable 1 m\","
         "\"category\":\"cables\",\"priceCents\":1290,\"quantity\":1}' http://127.0.0.1:8080/products/1", 200),
        ("curl -i -X DELETE http://127.0.0.1:8080/products/1", 204),
    ),
}


def compact(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def key(request):
    return json.dumps(request, sort_keys=True)


class M08SmokeTests(unittest.TestCase):
    def test_smoke_passes(self):
        with patch("builtins.print"):
            self.assertEqual(m08_smoke.run(require_curl=False), 0)

    def test_projects_follow_manifest_order(self):
        self.assertEqual([project for project, _ in m08_smoke.PROJECTS], [e["id"] for e in entries()])
        self.assertTrue(all(e["status"] == "published" and e["type"] == "project" for e in entries()))

    def test_every_published_curl_request_is_a_checked_case(self):
        steps = dict(m08_smoke.PROJECTS)
        for entry in entries():
            expected = [key(parse_curl(command, m08_smoke.FILES)) for command, _ in steps[entry["id"]]]
            for locale in LOCALES:
                shown = [key(parse_curl(line, m08_smoke.FILES)) for block in fences(entry, locale, "bash")
                         for line in block.splitlines() if line.startswith(("curl ", "curl.exe "))]
                with self.subTest(project=entry["id"], locale=locale):
                    # The validation block lists every checked step once, in the order the smoke runs them.
                    self.assertEqual(shown, expected)
            for command, _ in steps[entry["id"]]:
                self.assertEqual(normalized(command), normalized(normalized(command)))

    def test_status_tables_match_cases(self):
        steps = dict(m08_smoke.PROJECTS)
        for entry in entries():
            wanted = ["curl 28" if case["status"] == 0 else str(case["status"]) for _, case in steps[entry["id"]]]
            media = [case["mediaType"] or "-" for _, case in steps[entry["id"]]]
            for locale in LOCALES:
                tables = [block for block in fences(entry, locale, "text") if "Media type" in block.splitlines()[0]]
                with self.subTest(project=entry["id"], locale=locale):
                    self.assertEqual(len(tables), 1)
                    rows = [re.split(r"\s{2,}", line.strip()) for line in tables[0].splitlines()[1:]]
                    self.assertEqual([row[0] for row in rows], [str(i) for i in range(1, len(wanted) + 1)])
                    self.assertEqual([row[1] for row in rows], wanted)
                    self.assertEqual([row[2] for row in rows], media)

    def test_bodies_and_headers_shown_match_cases(self):
        steps = dict(m08_smoke.PROJECTS)
        for entry in entries():
            cases = [case for _, case in steps[entry["id"]]]
            bodies = {compact(case["body"]) for case in cases if case["body"] is not None}
            headers = {name + ": " + value for case in cases for name, value in case["headers"].items()
                       if value is not None}
            for locale in LOCALES:
                lesson = text(entry, locale)
                shown = set(re.findall(r"`(\{.*?\})`", lesson))
                shown_headers = set(re.findall(r'((?:%s): (?:"[^"]*"|[A-Za-z0-9/_-]+)(?:, [A-Z]+)*)' % "|".join(NAMES), lesson))
                with self.subTest(project=entry["id"], locale=locale):
                    self.assertLessEqual(shown, bodies)
                    for header in shown_headers:
                        self.assertTrue(any(h.startswith(header) for h in headers), header)

    def test_script_outputs_shown_are_the_ones_executed(self):
        for entry in entries():
            for locale in LOCALES:
                texts = fences(entry, locale, "text")
                commands = [line for block in fences(entry, locale, "bash") for line in block.splitlines()
                            if line.startswith("python ")]
                with self.subTest(project=entry["id"], locale=locale):
                    if entry["id"] == "m08.inventory-api-contract":
                        self.assertEqual(commands, [m08_smoke.CHECK_CMD])
                        self.assertIn(m08_smoke.FULL_OUTPUT, texts)
                    elif entry["id"] == "m08.paginated-sync-client":
                        self.assertIn(m08_smoke.SYNC_OUTPUT, texts)
                    else:
                        self.assertEqual(commands, [])

    def test_full_contract_extends_the_published_document(self):
        contract = m08_smoke.full_contract()
        published = m08_smoke.m07_smoke.OPENAPI
        self.assertEqual({k: v for k, v in contract["paths"].items() if k != "/lab/settings"}, published["paths"])
        self.assertEqual(set(contract["paths"]), set(published["paths"]) | {"/lab/settings"})
        for group, items in published["components"].items():
            self.assertEqual({k: contract["components"][group][k] for k in items}, items)

    def test_credentials_shown_are_the_published_examples(self):
        api = load_api()
        for entry in entries():
            for locale in LOCALES:
                shown = set(re.findall(r"practice-(?:token|key)-[a-z0-9]+", text(entry, locale)))
                with self.subTest(project=entry["id"], locale=locale):
                    self.assertLessEqual(shown - {"practice-token-unknown"}, set(api.BEARER_TOKENS) | set(api.API_KEYS))

    def test_every_project_links_its_reference_solution(self):
        for entry in entries():
            for locale in LOCALES:
                path = ROOT / entry["localizedPaths"][locale]
                with self.subTest(project=entry["id"], locale=locale):
                    self.assertIn("](solution/%s)" % path.name, text(entry, locale))
                    self.assertIn("](../%s)" % path.name, solution(entry, locale))

    def test_solution_commands_and_bodies_match_checked_requests(self):
        """Commands come from the project or from EXTRA, which runs on a fresh server with its expected status."""
        cases = dict(m08_smoke.PROJECTS)
        for entry in entries():
            checked = [key(parse_curl(command, m08_smoke.FILES)) for command, _ in cases[entry["id"]]]
            extra = [key(parse_curl(command)) for command, _ in EXTRA.get(entry["id"], ())]
            bodies = {compact(case["body"]) for _, case in cases[entry["id"]] if case["body"] is not None}
            for locale in LOCALES:
                page = solution(entry, locale)
                shown = [key(parse_curl(line)) for lang, body in FENCE.findall(page) if lang == "bash"
                         for line in body.splitlines() if line.startswith("curl ")]
                inline = set(re.findall(r"`(\{.*?\})`", page)) | {
                    line for lang, body in FENCE.findall(page) if lang == "http"
                    for line in body.splitlines() if line.startswith("{")}
                with self.subTest(project=entry["id"], locale=locale):
                    self.assertLessEqual(set(shown), set(checked + extra))
                    self.assertLessEqual(set(extra), set(shown))
                    self.assertLessEqual(inline, bodies)

    def test_extra_solution_requests_work(self):
        api = load_api()
        for project, steps in EXTRA.items():
            server, thread = api.start_in_thread()
            try:
                for command, status in steps:
                    with self.subTest(project=project, command=command):
                        got = urllib_call(server.url, parse_curl(command))
                        self.assertEqual(got[0], status)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(10)

    def test_published_solution_files_are_the_ones_shown_and_checked(self):
        contract = json.loads(m08_smoke.CONTRACT_SOLUTION.read_text(encoding="utf-8"))
        self.assertEqual(contract, m08_smoke.full_contract())
        by_id = {entry["id"]: entry for entry in entries()}
        script = m08_smoke.SYNC_SOLUTION.read_text(encoding="utf-8")
        for locale in LOCALES:
            with self.subTest(locale=locale):
                sync = FENCE.findall(solution(by_id["m08.paginated-sync-client"], locale))
                self.assertEqual([body for lang, body in sync if lang == "python"], [script])
                self.assertIn(("text", m08_smoke.SYNC_OUTPUT), sync)
                shown = FENCE.findall(solution(by_id["m08.inventory-api-contract"], locale))
                paths, components = [json.loads(body) for lang, body in shown if lang == "json"]
                self.assertEqual(paths, {"/lab/settings": contract["paths"]["/lab/settings"]})
                self.assertEqual(components["schemas"], {"Settings": contract["components"]["schemas"]["Settings"]})
                self.assertEqual(components["responses"], {"Problem": contract["components"]["responses"]["Problem"]})
                self.assertIn(("text", m08_smoke.FULL_OUTPUT), shown)


if __name__ == "__main__":
    unittest.main()
