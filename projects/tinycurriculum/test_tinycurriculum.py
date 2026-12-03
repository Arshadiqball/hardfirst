import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tinycurriculum

class TinyCurriculumTests(unittest.TestCase):
    def test_orders_easy_to_hard(self):
        ordered = tinycurriculum.rank([
            {"text": "hard", "difficulty": 3},
            {"text": "easy", "difficulty": 1},
            {"text": "mid", "difficulty": 2},
        ])
        config = tinycurriculum.training_config(ordered)
        self.assertEqual(config["order"], ["easy", "mid", "hard"])
        self.assertEqual(config["epochs"], 1)

    def test_ties_break_on_text(self):
        ordered = tinycurriculum.rank([
            {"text": "b", "difficulty": 1},
            {"text": "a", "difficulty": 1},
        ])
        self.assertEqual([note["text"] for note in ordered], ["a", "b"])

    def test_zero_difficulty_rejected(self):
        with self.assertRaises(ValueError):
            tinycurriculum.rank([{"text": "x", "difficulty": 0}])

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            tinycurriculum.rank([])

if __name__ == "__main__":
    unittest.main()
