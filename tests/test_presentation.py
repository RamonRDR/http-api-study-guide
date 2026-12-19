import unittest

from scripts import curriculum_qa, presentation


class PresentationTests(unittest.TestCase):
    def setUp(self):
        self.root = presentation.ROOT
        self.readmes = {
            locale: (self.root / path).read_text(encoding="utf-8")
            for locale, path in presentation.READMES.items()
        }

    def test_published_readmes(self):
        for locale, text in self.readmes.items():
            with self.subTest(locale=locale):
                self.assertEqual(presentation.check_readme(self.root, locale, text), [])

    def test_changed_nav_destination_and_duplicate_badge_detected(self):
        english = self.readmes["en"]
        wrong = english.replace("git-study-guide/blob/main/README.md", "git-study-guide/blob/main/CHANGELOG.md")
        self.assertIn("README.md: presentation header differs", presentation.check_readme(self.root, "en", wrong))
        duplicate = english + "\n![Duplicate](docs/assets/learning-hub/study-http-api-en.svg)\n"
        self.assertEqual(
            presentation.check_readme(self.root, "en", duplicate),
            ["README.md: current guide badge must appear once"],
        )

    def test_table_rejects_wrong_titles_first_entries_and_counts(self):
        source = self.readmes["en"]
        for from_text, to_text in (
            ("HTTP Messages & Methods", "HTTP methods"),
            ("modules/m01/message-structure/README.md", "modules/m01/headers/README.md"),
            ("Published entries: 93", "Published entries: 92"),
        ):
            with self.subTest(to_text=to_text):
                self.assertEqual(
                    presentation.check_readme(self.root, "en", source.replace(from_text, to_text)),
                    ["README.md: roadmap titles, links or counts differ"],
                )

    def test_unlinked_image_path_still_checked(self):
        source = self.readmes["pt-BR"] + "\n![Imagem](missing.png)\n"
        self.assertEqual(
            presentation.check_readme(self.root, "pt-BR", source),
            ["docs/localized/README.pt-BR.md: invalid local presentation reference missing.png"],
        )

    def test_external_policy_is_exact_and_scoped(self):
        link = "https://github.com/RamonRDR/learning-hub/blob/main/README.md"
        self.assertEqual(curriculum_qa.url_errors("README.md", link), [])
        for file, url in (
            ("README.md", link.replace("/main/", "/draft/")),
            ("docs/localized/README.pt-BR.md", link),
            ("modules/m00/example/README.md", link),
        ):
            with self.subTest(file=file, url=url):
                self.assertEqual(curriculum_qa.url_errors(file, url), [f"{file}: URL outside the guide policy {url}"])

    def test_locale_navigation_does_not_exempt_other_urls_from_parity(self):
        self.assertEqual(curriculum_qa.parity_errors(presentation.READMES, self.readmes), [])
        english = self.readmes["en"].replace(
            "Created and maintained by Ramon Rodriguez",
            "Created and maintained by Ramon Rodriguez https://example.com",
        )
        errors = curriculum_qa.parity_errors(presentation.READMES, {**self.readmes, "en": english})
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("URLs differ" in error and "https://example.com" in error for error in errors))
