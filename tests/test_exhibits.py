import unittest

from exhibits import display_name


class ExhibitNameTests(unittest.TestCase):
    def test_collapses_spaces_between_words(self):
        self.assertEqual(display_name("  Amber   Orchard "), "Amber Orchard")

    def test_blank_name_uses_fallback(self):
        self.assertEqual(display_name("  "), "Untitled exhibit")
