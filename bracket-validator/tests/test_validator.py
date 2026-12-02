import unittest

from bracket_validator import validate_brackets, highlight_errors

class TestBracketValidator(unittest.TestCase):

    def test_valid_round_brackets(self):
        self.assertTrue(validate_brackets("(hello)"))

    def test_valid_curly_brackets(self):
        self.assertTrue(validate_brackets("{hello}"))

    def test_valid_angle_brackets(self):
        self.assertTrue(validate_brackets("<hello>"))

    def test_valid_nested_brackets(self):
        self.assertTrue(validate_brackets("({<hello>})"))

    def test_unbalanced_closing_bracket(self):
        with self.assertRaisesRegex(
            ValueError, "Дужки незбалансовані"
        ):
            validate_brackets("(hello))")

    def test_unbalanced_opening_bracket(self):
        with self.assertRaisesRegex(
            ValueError, "Дужки незбалансовані"
        ):
            validate_brackets("(hello")

    def test_wrong_bracket_order(self):
        with self.assertRaisesRegex(
            ValueError, "Дужки незбалансовані"
        ):
            validate_brackets("({)}")

    def test_highlight_errors(self):
        text, markers = highlight_errors("(hello))")

        self.assertEqual(text, "(hello))")
        self.assertEqual(markers, "       ^")


if __name__ == "__main__":
    unittest.main()
