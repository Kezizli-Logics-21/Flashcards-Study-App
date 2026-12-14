import unittest

from services.answer_checker import check_answer


class TestAnswerChecker(unittest.TestCase):
    def test_exact_match(self):
        self.assertTrue(check_answer("commit", "commit"))

    def test_ignores_spaces_and_case(self):
        self.assertTrue(check_answer("  Commit ", "commit"))

    def test_wrong_answer_fails(self):
        self.assertFalse(check_answer("branch", "commit"))

    def test_empty_answer_fails(self):
        self.assertFalse(check_answer("", "commit"))

    def test_none_fails(self):
        self.assertFalse(check_answer(None, "commit"))


if __name__ == "__main__":
    unittest.main()
