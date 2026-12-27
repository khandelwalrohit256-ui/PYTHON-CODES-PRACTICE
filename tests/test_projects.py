from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from projects import guessing_game, number_explorer, student_analysis

ROOT = Path(__file__).resolve().parents[1]


class FixedRandom:
    def randint(self, low, high):
        assert low <= 7 <= high
        return 7


class GameTests(unittest.TestCase):
    def test_success_after_invalid_input(self):
        guesses = iter(["bad", "99", "3", "7"])
        output = []
        result = guessing_game.play_game(10, 2, rng=FixedRandom(), read=lambda _: next(guesses), write=output.append)
        self.assertTrue(result)
        self.assertIn("Correct! You guessed in 2 attempt(s).", output)
        self.assertIn("Guess is outside the allowed range.", output)

    def test_loss(self):
        guesses = iter(["8", "9"])
        output = []
        result = guessing_game.play_game(10, 2, rng=FixedRandom(), read=lambda _: next(guesses), write=output.append)
        self.assertFalse(result)
        self.assertEqual(output[-1], "No attempts left. The number was 7.")

    def test_invalid_config(self):
        with self.assertRaises(ValueError):
            guessing_game.play_game(0)
        with self.assertRaises(ValueError):
            guessing_game.play_game(10, 0)


class NumberExplorerTests(unittest.TestCase):
    def test_classification(self):
        self.assertTrue(number_explorer.classify(153)["armstrong"])
        self.assertTrue(number_explorer.classify(28)["perfect"])
        self.assertFalse(number_explorer.classify(1)["prime"])


class StudentAnalysisTests(unittest.TestCase):
    def test_sample(self):
        records = student_analysis.load_records(ROOT / "data/sample_students.csv")
        summary = student_analysis.summarize(records)
        self.assertEqual(summary["count"], 6)
        self.assertAlmostEqual(summary["mean"], 502 / 6)
        self.assertEqual(summary["minimum"], 68)
        self.assertEqual(summary["maximum"], 96)
        self.assertAlmostEqual(summary["group_means"]["A"], 250 / 3)

    def test_invalid_csv(self):
        cases = [
            "student_id,group\nS1,A\n",
            "student_id,group,marks\nS1,A,NaN\n",
            "student_id,group,marks\nS1,A,101\n",
            "student_id,group,marks\nS1,A,80\nS1,A,70\n",
            "student_id,group,marks\n",
            "student_id,group,marks\n,A,40\n",
            "student_id,group,marks\nS1,A\n",
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.csv"
            for contents in cases:
                with self.subTest(contents=contents):
                    path.write_text(contents, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        student_analysis.load_records(path)

    def test_empty_summary(self):
        with self.assertRaises(ValueError):
            student_analysis.summarize([])


class CLITests(unittest.TestCase):
    def run_cli(self, *args, input_text=None):
        return subprocess.run([sys.executable, "-m", *args], cwd=ROOT, text=True,
                              input=input_text, capture_output=True, timeout=10)

    def test_number_explorer(self):
        result = self.run_cli("projects.number_explorer", "153")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("armstrong: True", result.stdout)

    def test_text_analyzer(self):
        result = self.run_cli("projects.text_analyzer", "--text", "Hello hello")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("word_count: 2", result.stdout)

    def test_student_cli(self):
        result = self.run_cli("projects.student_analysis", "data/sample_students.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Records: 6", result.stdout)

    def test_bad_student_cli(self):
        result = self.run_cli("projects.student_analysis", "missing.csv")
        self.assertEqual(result.returncode, 2)
        self.assertIn("error:", result.stderr)

    def test_game_exit(self):
        result = self.run_cli("projects.guessing_game", input_text="exit\n")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_imports_are_quiet(self):
        modules = ["practice.basics", "practice.number_tools", "practice.strings",
                   "practice.collection_tools", "practice.algorithms", "practice.oop",
                   "practice.files", "projects.guessing_game", "projects.number_explorer",
                   "projects.text_analyzer", "projects.student_analysis"]
        result = subprocess.run([sys.executable, "-c", ";".join(f"import {name}" for name in modules)],
                                cwd=ROOT, text=True, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")

    def test_practice_demos(self):
        for module in ["basics", "number_tools", "strings", "collection_tools", "algorithms", "oop", "files"]:
            with self.subTest(module=module):
                result = self.run_cli(f"practice.{module}")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(result.stdout.strip())


if __name__ == "__main__":
    unittest.main()
