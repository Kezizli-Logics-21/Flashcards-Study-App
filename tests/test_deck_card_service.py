import unittest

from services import deck_card_service as svc


def empty_data():
    return {"decks": [], "cards": []}


class TestDecks(unittest.TestCase):
    def test_add_deck(self):
        data = empty_data()
        deck = svc.add_deck(data, "  Git terms ")
        self.assertEqual(deck, {"id": 1, "name": "Git terms"})
        self.assertEqual(len(data["decks"]), 1)

    def test_empty_deck_name_rejected(self):
        data = empty_data()
        for bad in ["", "   ", None]:
            with self.assertRaises(ValueError):
                svc.add_deck(data, bad)
        self.assertEqual(data["decks"], [])

    def test_delete_deck_removes_its_cards(self):
        data = empty_data()
        d1 = svc.add_deck(data, "A")
        d2 = svc.add_deck(data, "B")
        svc.add_card(data, d1["id"], "q1", "a1")
        svc.add_card(data, d2["id"], "q2", "a2")
        self.assertTrue(svc.delete_deck(data, d1["id"]))
        self.assertEqual(len(data["decks"]), 1)
        self.assertEqual([c["question"] for c in data["cards"]], ["q2"])

    def test_delete_missing_deck_returns_false(self):
        self.assertFalse(svc.delete_deck(empty_data(), 99))


class TestCards(unittest.TestCase):
    def setUp(self):
        self.data = empty_data()
        self.deck = svc.add_deck(self.data, "Git terms")

    def test_add_card(self):
        card = svc.add_card(self.data, self.deck["id"], "What is a commit?", "A snapshot")
        self.assertEqual(card["deckId"], self.deck["id"])
        self.assertEqual(len(svc.get_cards(self.data, self.deck["id"])), 1)

    def test_empty_question_or_answer_rejected(self):
        with self.assertRaises(ValueError):
            svc.add_card(self.data, self.deck["id"], "", "answer")
        with self.assertRaises(ValueError):
            svc.add_card(self.data, self.deck["id"], "question", "  ")
        self.assertEqual(self.data["cards"], [])

    def test_add_card_to_missing_deck_rejected(self):
        with self.assertRaises(ValueError):
            svc.add_card(self.data, 99, "q", "a")

    def test_edit_card(self):
        card = svc.add_card(self.data, self.deck["id"], "q", "a")
        svc.edit_card(self.data, card["id"], "new q", "new a")
        self.assertEqual(self.data["cards"][0]["question"], "new q")
        self.assertEqual(self.data["cards"][0]["answer"], "new a")

    def test_edit_with_empty_value_keeps_old_card(self):
        card = svc.add_card(self.data, self.deck["id"], "q", "a")
        with self.assertRaises(ValueError):
            svc.edit_card(self.data, card["id"], "", "a")
        self.assertEqual(self.data["cards"][0]["question"], "q")

    def test_edit_missing_card_rejected(self):
        with self.assertRaises(ValueError):
            svc.edit_card(self.data, 99, "q", "a")

    def test_delete_card(self):
        card = svc.add_card(self.data, self.deck["id"], "q", "a")
        self.assertTrue(svc.delete_card(self.data, card["id"]))
        self.assertEqual(self.data["cards"], [])

    def test_delete_missing_card_returns_false(self):
        self.assertFalse(svc.delete_card(self.data, 99))

    def test_ids_are_unique_after_delete(self):
        c1 = svc.add_card(self.data, self.deck["id"], "q1", "a1")
        c2 = svc.add_card(self.data, self.deck["id"], "q2", "a2")
        svc.delete_card(self.data, c1["id"])
        c3 = svc.add_card(self.data, self.deck["id"], "q3", "a3")
        self.assertNotEqual(c3["id"], c2["id"])


if __name__ == "__main__":
    unittest.main()
