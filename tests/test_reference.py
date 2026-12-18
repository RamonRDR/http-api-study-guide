import copy
import json
import re
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

from scripts import reference
from scripts.assessments import RECORDS
from scripts.reference import (CATALOG, LOCALES, catalog_errors, pages, reference_errors, render)
from scripts.validate_curriculum import parse_json, validate_manifest

ROOT = Path(__file__).resolve().parent.parent
FENCE = re.compile(r"^```bash\n(.*?)\n```$", re.M | re.S)


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = load("curriculum/manifest.json")
        cls.schema = load("schemas/curriculum-manifest.schema.json")
        cls.catalog = load(CATALOG)
        cls.entries = [e for m in cls.manifest["modules"] for e in m["entries"] if e["type"] == "reference-category"]
        cls.contents = {path: (ROOT / path).read_text(encoding="utf-8") for path, _ in pages(cls.catalog, cls.manifest)}

    def changed(self, edit):
        catalog = copy.deepcopy(self.catalog)
        edit(catalog)
        return catalog_errors(catalog, self.manifest)

    def first(self, catalog):
        return catalog["categories"][0]["entries"][0]

    def test_catalog_matches_manifest_and_pages(self):
        self.assertEqual(catalog_errors(self.catalog, self.manifest), [])
        self.assertEqual(reference_errors(self.catalog, self.manifest, self.contents), [])
        self.assertEqual(len(self.contents), 3 * len(self.entries))
        self.assertEqual(sum(len(c["entries"]) for c in self.catalog["categories"]), 100)
        for category, entry in zip(self.catalog["categories"], self.entries):
            self.assertEqual(category["id"], entry["id"])
            self.assertEqual(len(category["entries"]), entry["targetOperations"])

    def test_catalog_is_strict_json(self):
        text = (ROOT / CATALOG).read_text(encoding="utf-8")
        self.assertEqual(parse_json(text), self.catalog)
        self.assertTrue(text.endswith("}\n") and "\r" not in text)

    def test_pages_have_the_same_structure_in_every_locale(self):
        for entry in self.entries:
            shapes = []
            for locale in LOCALES:
                lines = self.contents[entry["localizedPaths"][locale]].split("\n")
                shapes.append([re.sub(r"[^#`]", "", line)[:3] for line in lines])
                self.assertEqual(lines[0], "# " + entry["titles"][locale])
            self.assertEqual(shapes[0], shapes[1])
            self.assertEqual(shapes[0], shapes[2])

    def test_every_example_is_a_loopback_curl_fence(self):
        commands = [i["example"]["command"] for c in self.catalog["categories"] for i in c["entries"] if "example" in i]
        self.assertGreaterEqual(len(commands), 90)
        found = []
        for entry in self.entries:
            found += FENCE.findall(self.contents[entry["localizedPaths"]["en"]])
        self.assertEqual(found, commands)
        for command in commands:
            self.assertTrue(command.startswith("curl "), command)
            self.assertIn("http://127.0.0.1:8080/", command)
            self.assertNotRegex(command, r"://(?!127\.0\.0\.1:8080/|localhost:[0-9]+')")

    def test_edited_page_is_rejected(self):
        path = self.entries[0]["localizedPaths"]["pt-BR"]
        contents = dict(self.contents, **{path: self.contents[path].replace("Intenção:", "Intencao:", 1)})
        errors = reference_errors(self.catalog, self.manifest, contents)
        self.assertEqual(len(errors), 1)
        self.assertIn(path, errors[0])
        missing = dict(self.contents)
        del missing[path]
        self.assertTrue(reference_errors(self.catalog, self.manifest, missing))

    def test_validate_manifest_requires_the_catalog(self):
        paths = list(self.contents) + [p for m in self.manifest["modules"] for e in m["entries"]
                                       if e["status"] == "published" and e["type"] != "reference-category"
                                       for p in e["localizedPaths"].values()]
        contents = {p: (ROOT / p).read_text(encoding="utf-8") for p in paths}
        contents[RECORDS] = (ROOT / RECORDS).read_text(encoding="utf-8")
        self.assertIn("published reference needs a tracked " + CATALOG,
                      validate_manifest(self.manifest, self.schema, paths, contents))
        contents[CATALOG] = (ROOT / CATALOG).read_text(encoding="utf-8")
        self.assertEqual(validate_manifest(self.manifest, self.schema, paths, contents), [])
        contents[CATALOG] = contents[CATALOG].replace('"categories"', '"categories": [], "categories"', 1)
        with self.assertRaises(ValueError):
            validate_manifest(self.manifest, self.schema, paths, contents)

    def test_structure_errors(self):
        for edit in (lambda c: c.update(extra=1),
                     lambda c: c["categories"].append("text"),
                     lambda c: c["categories"][0].update(entries={}),
                     lambda c: c["categories"][0]["entries"].append(None),
                     lambda c: c["categories"].reverse(),
                     lambda c: c["categories"][0]["entries"].pop(),
                     lambda c: self.first(c).update(name=c["categories"][0]["entries"][1]["name"]),
                     lambda c: self.first(c).update(note="x")):
            with self.subTest(edit=edit):
                self.assertTrue(self.changed(edit))
        self.assertTrue(catalog_errors([], self.manifest))

    def test_prose_must_be_plain(self):
        for bad in ("Use <b>bold</b>.", "A `code` span.", "An *emphasis*.", "A [link](x).", "A | pipe.",
                    "Back\\slash.", "Two\nlines.", "Carriage\rreturn.", "An &amp; entity.", "A &#42; reference.", " ", None):
            for field in ("intent", "effect", "clients"):
                with self.subTest(bad=bad, field=field):
                    self.assertTrue(self.changed(lambda c: self.first(c)[field].update({"es": bad})))
        self.assertTrue(self.changed(lambda c: self.first(c)["intent"].pop("pt-BR")))
        self.assertTrue(self.changed(lambda c: self.first(c).update(name="A *star*")))
        self.assertEqual(self.changed(lambda c: self.first(c)["effect"].update({"en": "Fish & chips, 5 > 3"})) != [], True)
        self.assertEqual(self.changed(lambda c: self.first(c)["effect"].update({"en": "Fish & chips; 100%."})), [])

    def test_syntax_and_example_rules(self):
        for syntax in ("a `b`", "two\nlines", "cr\r", "", "  ", 7):
            with self.subTest(syntax=syntax):
                self.assertTrue(self.changed(lambda c: self.first(c).update(syntax=syntax)))
        for example in ({"command": "wget http://127.0.0.1:8080/", "status": 200},
                        {"command": "curl -i https://example.com/", "status": 200},
                        {"command": "curl -i http://127.0.0.1:8080/\ncurl x", "status": 200},
                        {"command": "curl -i http://127.0.0.1:8080/health", "status": "200"},
                        {"command": "curl -i http://127.0.0.1:8080/health", "status": True},
                        {"command": "curl -i http://127.0.0.1:8080/health"},
                        {"command": "curl -i http://127.0.0.1:8080/health", "status": 200, "note": "x"},
                        {"command": "curl -i http://127.0.0.1:8080/health http://example.com/", "status": 200},
                        {"command": "curl -i -H 'Origin: http://localhost:3000' ftp://127.0.0.1:8080/x", "status": 200},
                        {"command": "curl -i 'HTTPS://example.com/?u=http://127.0.0.1:8080/'", "status": 200},
                        {"command": 5, "status": 200}, "curl -i http://127.0.0.1:8080/health", None):
            with self.subTest(example=example):
                self.assertTrue(self.changed(lambda c: self.first(c).update(example=example)))

    def test_uploaded_files_must_be_declared(self):
        upload = "curl -i -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo"
        good = {"command": upload, "status": 200, "files": {"notes.txt": "Cable test notes\n"}}
        self.assertEqual(self.changed(lambda c: self.first(c).update(example=good)), [])
        for example in ({"command": upload, "status": 200},
                        dict(good, files={}),
                        dict(good, files=[]),
                        dict(good, files={"other.txt": "Cable test notes\n"}),
                        dict(good, files={"notes.txt": "Cable test notes\n", "extra.txt": "x\n"}),
                        dict(good, files={"notes.txt": "Cable test notes"}),
                        dict(good, files={"notes.txt": "two\nlines\n"}),
                        dict(good, files={"notes.txt": "<b>x</b>\n"}),
                        dict(good, files={"notes.txt": "\n"}),
                        dict(good, files={"notes.txt": 5}),
                        {"command": "curl -i http://127.0.0.1:8080/health", "status": 200, "files": {"notes.txt": "x\n"}}):
            with self.subTest(example=example):
                self.assertTrue(self.changed(lambda c: self.first(c).update(example=example)))
        entry, category = self.entries[0], copy.deepcopy(self.catalog["categories"][0])
        category["entries"][0]["example"] = good
        page = render(entry, category, "pt-BR", None, None)
        self.assertIn("Crie notes.txt na pasta atual com este conteúdo:\n\n```text\nCable test notes\n```\n\n```bash\n"
                      + upload + "\n```", page)

    def test_every_upload_page_shows_its_file(self):
        for category, entry in zip(self.catalog["categories"], self.entries):
            for item in category["entries"]:
                if "@" in item.get("example", {}).get("command", ""):
                    for locale in LOCALES:
                        page = self.contents[entry["localizedPaths"][locale]]
                        self.assertIn("```text\nCable test notes\n```", page)

    def test_urllib_redirect_claims_hold(self):
        """urllib follows GET and HEAD, turns POST into GET on 301 to 303, and raises for other writes."""
        class Handler(BaseHTTPRequestHandler):
            def answer(self):
                self.rfile.read(int(self.headers.get("Content-Length") or 0))
                if self.path.startswith("/to/"):
                    code = int(self.path.split("/")[2])
                    self.send_response(code)
                    self.send_header("Location", "/done")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                body = self.command.encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            do_GET = do_POST = do_PUT = do_PATCH = answer

            def log_message(self, *args):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        opener = build_opener(ProxyHandler({}))
        base = "http://127.0.0.1:%d/to/" % server.server_address[1]
        try:
            for code in (301, 302, 303, 307, 308):
                with opener.open(Request(base + str(code)), timeout=10) as response:
                    self.assertEqual(response.read(), b"GET")
            for code in (301, 302, 303):
                with opener.open(Request(base + str(code), data=b"x", method="POST"), timeout=10) as response:
                    self.assertEqual(response.read(), b"GET")
            for method, code in (("POST", 307), ("POST", 308), ("PUT", 301), ("PATCH", 308)):
                with self.subTest(method=method, code=code), self.assertRaises(HTTPError) as caught:
                    opener.open(Request(base + str(code), data=b"x", method=method), timeout=10)
                caught.exception.close()
                self.assertEqual(caught.exception.code, code)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(10)
        texts = {(c["id"], i["name"]): i["clients"] for c in self.catalog["categories"] for i in c["entries"]}
        qualified = {"en": "only for GET and HEAD", "pt-BR": "só em GET e HEAD", "es": "solo en GET y HEAD"}
        for key in (("m09.status-codes", "301 Moved Permanently"), ("m09.response-headers", "Location"),
                    ("m09.curl-options", "-L")):
            for locale in LOCALES:
                with self.subTest(entry=key, locale=locale):
                    self.assertIn("urllib", texts[key][locale])
                    self.assertIn(qualified[locale], texts[key][locale])

    def test_urllib_header_claims_hold(self):
        """urllib sends no Accept, form-encodes data by default and does not use credentials in URLs."""
        seen = []

        class Handler(BaseHTTPRequestHandler):
            def answer(self):
                self.rfile.read(int(self.headers.get("Content-Length") or 0))
                seen.append(self.headers)
                self.send_response(200)
                self.send_header("Content-Length", "0")
                self.end_headers()
            do_GET = do_POST = answer

            def log_message(self, *args):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        opener = build_opener(ProxyHandler({}))
        port = server.server_address[1]
        try:
            opener.open("http://127.0.0.1:%d/" % port, timeout=10).close()
            self.assertIsNone(seen[-1]["Accept"])
            self.assertTrue(seen[-1]["User-Agent"].startswith("Python-urllib/"))
            opener.open(Request("http://127.0.0.1:%d/" % port, data=b"a=1"), timeout=10).close()
            self.assertEqual(seen[-1]["Content-Type"], "application/x-www-form-urlencoded")
            # The credentials stay in the host name urllib would connect to; no Authorization is built.
            request = Request("http://learner:practice-only@127.0.0.1:%d/" % port)
            self.assertEqual(request.host, "learner:practice-only@127.0.0.1:%d" % port)
            self.assertFalse(request.has_header("Authorization"))
            self.assertEqual(len(seen), 2)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(10)
        texts = {(c["id"], i["name"]): i["clients"]["en"] for c in self.catalog["categories"] for i in c["entries"]}
        self.assertIn("urllib sends no Accept header", texts[("m09.request-headers", "Accept")])
        self.assertIn("urllib sends form encoding by default", texts[("m09.request-headers", "Content-Type")])
        self.assertIn("urllib does not support them", texts[("m09.authentication", "Credentials in URLs")])

    def test_render_is_deterministic_and_linked(self):
        entry, category = self.entries[0], self.catalog["categories"][0]
        page = render(entry, category, "en", None, self.entries[1])
        self.assertEqual(page, render(entry, category, "en", None, self.entries[1]))
        self.assertIn("[Guide](../../README.md)", page)
        self.assertIn("[Next: %s](../%s/README.md)" % (self.entries[1]["titles"]["en"],
                                                      self.entries[1]["localizedPaths"]["en"].split("/")[1]), page)
        self.assertNotIn("Previous", page)
        self.assertTrue(page.endswith("\n") and not page.endswith("\n\n"))

    def test_main_check_and_write(self):
        self.assertEqual(reference.main([]), 0)


if __name__ == "__main__":
    unittest.main()
