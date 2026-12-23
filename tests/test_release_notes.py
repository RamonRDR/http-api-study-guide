import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts import release_notes
from scripts.presentation import READMES
from scripts.validate import ROOT


class ReleaseNotesTests(unittest.TestCase):
    def documents(self, locale):
        readme = READMES[locale]
        paths = release_notes.NOTES[locale], readme, readme.replace("README", "CHANGELOG")
        return [(ROOT / path).read_text(encoding="utf-8") for path in paths]

    def test_three_published_note_sets(self):
        for locale in READMES:
            with self.subTest(locale=locale):
                self.assertEqual(release_notes.check_locale(ROOT, locale, *self.documents(locale)), [])

    def test_release_table_rejects_stale_count_or_extra_row(self):
        notes, readme, log = self.documents("en")
        for changed in (
            notes.replace("| Reference entries | 100 |", "| Reference entries | 99 |"),
            notes.replace("| Mock interviews | 3 |", "| Mock interviews | 3 |\n| Extras | 1 |"),
        ):
            with self.subTest(changed=changed):
                self.assertEqual(
                    release_notes.check_locale(ROOT, "en", changed, readme, log),
                    ["docs/releases/v1.0.0.md: release inventory differs from the published catalogs"],
                )

    def test_actual_reference_catalog_is_recounted(self):
        with TemporaryDirectory() as directory:
            candidate = Path(directory)
            for name in ("curriculum/manifest.json", "curriculum/assessments.json", "reference/catalog.json"):
                path = candidate / name
                path.parent.mkdir(exist_ok=True)
                path.write_bytes((ROOT / name).read_bytes())
            path = candidate / "reference/catalog.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["categories"][0]["entries"].pop()
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(
                release_notes.check_locale(candidate, "en", *self.documents("en")),
                ["docs/releases/v1.0.0.md: release inventory differs from the published catalogs"],
            )

    def test_only_a_localized_unreleased_section_may_precede_the_release(self):
        for locale, title in release_notes.UNRELEASED.items():
            notes, readme, log = self.documents(locale)
            with self.subTest(locale=locale):
                self.assertEqual(log.splitlines()[4], f"## {title}")
                self.assertEqual(release_notes.check_locale(ROOT, locale, notes, readme, log), [])
                start, end = log.index(f"## {title}"), log.index("## 1.0.0")
                without = log[:start] + log[end:]
                self.assertEqual(release_notes.check_locale(ROOT, locale, notes, readme, without), [])
                for changed in (log.replace(f"## {title}", "## Draft"), log[:end],
                                log[:end] + "## 0.9.0\n\n" + log[end:]):
                    self.assertEqual(release_notes.check_locale(ROOT, locale, notes, readme, changed),
                                     [f"{locale}: changelog release section or localized notes link differs"])

    def test_changelog_and_readme_require_the_correct_locale(self):
        notes, readme, log = self.documents("pt-BR")
        wrong = "v1.0.0.es.md"
        self.assertEqual(
            release_notes.check_locale(
                ROOT, "pt-BR", notes, readme.replace("v1.0.0.pt-BR.md", wrong), log.replace("v1.0.0.pt-BR.md", wrong)
            ),
            ["docs/localized/README.pt-BR.md: release version or localized notes link differs",
             "pt-BR: changelog release section or localized notes link differs"],
        )

    def test_limitations_are_required(self):
        notes, readme, log = self.documents("es")
        self.assertEqual(
            release_notes.check_locale(ROOT, "es", notes.replace("Limitaciones conocidas", "Límites"), readme, log),
            ["docs/releases/v1.0.0.es.md: known limitations section is missing"],
        )
