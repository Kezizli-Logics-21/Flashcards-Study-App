import unittest

from services.scoring import calculate_score


class TestScoring(unittest.TestCase):
    def test_three_of_five(self):
        self.assertEqual(calculate_score(3, 5),
                         {"correct": 3, "total": 5, "percentage": 60.0})

    def test_perfect_score(self):
        self.assertEqual(calculate_score(4, 4)["percentage"], 100.0)

    def test_zero_correct(self):
        self.assertEqual(calculate_score(0, 5)["percentage"], 0.0)

    def test_zero_questions_does_not_crash(self):
        self.assertEqual(calculate_score(0, 0)["percentage"], 0.0)

    def test_rounding(self):
        self.assertEqual(calculate_score(1, 3)["percentage"], 33.3)

    def test_invalid_score_rejected(self):
        with self.assertRaises(ValueError):
            calculate_score(6, 5)
        with self.assertRaises(ValueError):
            calculate_score(-1, 5)


if __name__ == "__main__":
    unittest.main()
