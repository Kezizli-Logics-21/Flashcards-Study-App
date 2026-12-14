import os
import tempfile
import unittest

from storage.storage import load_data, save_data, next_id


class TestStorage(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "data.json")

    def tearDown(self):
        self.tmp.cleanup()

    def test_missing_file_returns_empty(self):
        self.assertEqual(load_data(self.path), {"decks": [], "cards": []})

    def test_save_then_load(self):
        data = {
            "decks": [{"id": 1, "name": "Git terms"}],
            "cards": [{"id": 1, "deckId": 1, "question": "q", "answer": "a"}],
        }
        save_data(data, self.path)
        self.assertEqual(load_data(self.path), data)

    def test_corrupted_file_returns_empty(self):
        with open(self.path, "w") as f:
            f.write("{not valid json")
        self.assertEqual(load_data(self.path), {"decks": [], "cards": []})

    def test_next_id_empty_list(self):
        self.assertEqual(next_id([]), 1)

    def test_next_id_uses_highest(self):
        self.assertEqual(next_id([{"id": 1}, {"id": 5}]), 6)


if __name__ == "__main__":
    unittest.main()
