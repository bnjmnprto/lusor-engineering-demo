import unittest

from exhibits import card_title, display_name


class ExhibitNameTests(unittest.TestCase):
    def test_collapses_spaces_between_words(self):
        self.assertEqual(display_name("  Amber   Orchard "), "Amber Orchard")

    def test_blank_name_uses_fallback(self):
        self.assertEqual(display_name("  "), "Untitled exhibit")


class ExhibitCardTests(unittest.TestCase):
    def test_card_heading_includes_normalized_name(self):
        self.assertEqual(card_title("  Amber   Orchard "), "Exhibit: Amber Orchard")
