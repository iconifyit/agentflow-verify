"""Tests for the beta component's URL slug normalization contract.

Covers the acceptance criteria and output invariants recorded in
docs/plans/item-5-beta-slugs/item-5-beta-slugs-test-plan-0.0.1.md.
"""

import re
import unittest

from src.beta.slugs import normalize

# Titles that normalize to a non-empty slug, used by the invariant tests.
VALID_TITLES = (
    "Hello World",
    "Quarterly Report",
    "user_profile_settings",
    "Release \t\n  Notes",
    "Hello, World!",
    "ABC123",
    "Café",
    "Version 2.0 Notes",
    "  -Quarterly Report-  ",
)

SLUG_PATTERN = re.compile(r"\A[a-z0-9-]+\Z")


class NormalizeTests(unittest.TestCase):
    """Behavioral contract of normalize()."""

    def test_normalizes_a_two_word_title(self):
        # Two capitalized words separated by one space.
        self.assertEqual(normalize("Hello World"), "hello-world")

    def test_separator_runs_collapse_to_one_hyphen(self):
        # Each run of whitespace or underscores, however long or mixed,
        # becomes exactly one hyphen.
        cases = (
            ("one space", "Quarterly Report", "quarterly-report"),
            ("single underscores", "user_profile_settings", "user-profile-settings"),
            ("run of underscores", "Release__Notes", "release-notes"),
            ("run of spaces", "Release   Notes", "release-notes"),
            ("tab and newline", "Release\tNotes\n2026", "release-notes-2026"),
            ("mixed whitespace run", "Release \t\n  Notes", "release-notes"),
            ("underscore beside space", "Release_ Notes", "release-notes"),
        )
        for label, title, expected in cases:
            with self.subTest(separator=label):
                self.assertEqual(normalize(title), expected)

    def test_disallowed_characters_are_dropped_after_lowercasing(self):
        # Characters outside [a-z0-9-] are discarded, but only after the
        # title is lowercased, so uppercase letters survive as lowercase
        # and digits survive unchanged.
        cases = (
            ("punctuation beside words", "Hello, World!", "hello-world"),
            ("uppercase survives the drop", "ABC123", "abc123"),
            ("non-ascii letter", "Café", "caf"),
            ("symbols in a token", "C++ Primer", "c-primer"),
            ("colon and bang", "Q3 Roadmap: Draft!", "q3-roadmap-draft"),
            ("digits retained, dot dropped", "Version 2.0 Notes", "version-20-notes"),
        )
        for label, title, expected in cases:
            with self.subTest(characters=label):
                self.assertEqual(normalize(title), expected)

    def test_leading_and_trailing_hyphens_are_removed(self):
        # Hyphens at either end are stripped, whether they came from
        # surrounding whitespace or were present in the title.
        cases = (
            ("surrounding whitespace", "  Hello World  ", "hello-world"),
            ("literal edge hyphens", "-Hello World-", "hello-world"),
            ("whitespace and hyphens", "  -Quarterly Report-  ", "quarterly-report"),
        )
        for label, title, expected in cases:
            with self.subTest(edges=label):
                self.assertEqual(normalize(title), expected)

    def test_empty_result_is_rejected(self):
        # A title carrying no slug-eligible character is invalid, by every
        # route that reduces to an empty slug.
        cases = (
            ("empty string", ""),
            ("whitespace only", "   "),
            ("underscores only", "___"),
            ("hyphens only", "---"),
            ("ascii punctuation only", "!!!"),
            ("non-ascii only", "…"),
        )
        for label, title in cases:
            with self.subTest(title=label):
                with self.assertRaises(ValueError):
                    normalize(title)

    def test_slug_character_class_invariant(self):
        # Every slug contains only [a-z0-9-] and never begins or ends
        # with a hyphen, whatever the title contained.
        for title in VALID_TITLES:
            with self.subTest(title=title):
                slug = normalize(title)
                self.assertRegex(slug, SLUG_PATTERN)
                self.assertFalse(slug.startswith("-"))
                self.assertFalse(slug.endswith("-"))

    def test_normalization_is_idempotent(self):
        # A slug is already in normal form, so normalizing it again
        # must return it unchanged.
        for title in VALID_TITLES:
            with self.subTest(title=title):
                slug = normalize(title)
                self.assertEqual(normalize(slug), slug)


if __name__ == "__main__":
    unittest.main()
