import unittest
from unittest.mock import patch
from io import StringIO

from ui.quiz import start_quiz
from services.deck_card_service import add_deck, add_card


class TestQuiz(unittest.TestCase):

    def setUp(self):
        self.data = {"decks": [], "cards": []}

        self.deck = add_deck(self.data, "Git terms")
        self.empty_deck = add_deck(self.data, "Empty deck")

        add_card(
            self.data,
            self.deck["id"],
            "Initialize a repository?",
            "git init"
        )

        add_card(
            self.data,
            self.deck["id"],
            "Show repository status?",
            "git status"
        )

    def run_quiz(self, answers, deck_id):
        with patch("builtins.input", side_effect=answers):
            with patch("sys.stdout", new_callable=StringIO) as output:
                start_quiz(self.data, deck_id)

        return output.getvalue()

    def test_empty_deck(self):
        result = self.run_quiz([], self.empty_deck["id"])
        self.assertIn("This deck has no cards", result)

    def test_invalid_deck(self):
        result = self.run_quiz([], 99)
        self.assertIn("Deck not found", result)

    def test_all_correct(self):
        result = self.run_quiz(
            ["git init", "git status", "2"],
            self.deck["id"]
        )
        self.assertIn("100.0%", result)

    def test_wrong_answer(self):
        result = self.run_quiz(
            ["wrong", "git status", "2"],
            self.deck["id"]
        )
        self.assertIn("Wrong!", result)
        self.assertIn("Expected answer: git init", result)
        self.assertIn("50.0%", result)

    def test_case_and_spaces(self):
        result = self.run_quiz(
            ["  GIT INIT  ", "GIT STATUS", "2"],
            self.deck["id"]
        )
        self.assertIn("100.0%", result)

    def test_retry_quiz(self):
        result = self.run_quiz(
            [
                "wrong", "wrong", "1",
                "git init", "git status", "2"
            ],
            self.deck["id"]
        )
        self.assertIn("Percentage: 0.0%", result)
        self.assertIn("Percentage: 100.0%", result)

    def test_invalid_menu_option(self):
        result = self.run_quiz(
            ["git init", "git status", "9", "2"],
            self.deck["id"]
        )
        self.assertIn("Invalid option", result)

    def test_selected_deck_only(self):
        another_deck = add_deck(self.data, "English")

        add_card(
            self.data,
            another_deck["id"],
            "Opposite of hot?",
            "cold"
        )

        result = self.run_quiz(
            ["git init", "git status", "2"],
            self.deck["id"]
        )

        self.assertIn("Total questions: 2", result)
        self.assertNotIn("Opposite of hot?", result)


if __name__ == "__main__":
    unittest.main()
