"""Basic tests for quiz.py. Run with: python -m unittest"""

import unittest

from quiz import SAMPLE_QUESTIONS, format_question, is_correct, normalise_answer, run_quiz


class NormaliseAnswerTests(unittest.TestCase):
    def test_letter_answers(self):
        self.assertEqual(normalise_answer("A", 4), 0)
        self.assertEqual(normalise_answer(" b ", 4), 1)
        self.assertEqual(normalise_answer("D", 4), 3)

    def test_number_answers(self):
        self.assertEqual(normalise_answer("1", 4), 0)
        self.assertEqual(normalise_answer("4", 4), 3)

    def test_invalid_answers(self):
        self.assertIsNone(normalise_answer("", 4))
        self.assertIsNone(normalise_answer(None, 4))
        self.assertIsNone(normalise_answer("E", 4))
        self.assertIsNone(normalise_answer("5", 4))
        self.assertIsNone(normalise_answer("maybe", 4))


class QuestionTests(unittest.TestCase):
    def test_sample_questions_are_well_formed(self):
        self.assertTrue(SAMPLE_QUESTIONS)
        for question in SAMPLE_QUESTIONS:
            self.assertTrue(question["question"].strip())
            self.assertGreaterEqual(len(question["options"]), 2)
            self.assertIn(question["answer"], range(len(question["options"])))

    def test_is_correct(self):
        question = SAMPLE_QUESTIONS[0]
        self.assertTrue(is_correct(question, question["answer"]))
        wrong = (question["answer"] + 1) % len(question["options"])
        self.assertFalse(is_correct(question, wrong))

    def test_format_question_lists_options(self):
        text = format_question(1, SAMPLE_QUESTIONS[0])
        self.assertIn("Q1.", text)
        self.assertIn("A.", text)


class RunQuizTests(unittest.TestCase):
    def test_run_quiz_scores_answers(self):
        questions = SAMPLE_QUESTIONS[:2]
        answers = iter(["A", "A"])  # first correct, second incorrect
        output = []
        score = run_quiz(
            questions=questions,
            input_fn=lambda prompt: next(answers),
            output_fn=output.append,
        )
        self.assertEqual(score, 1)
        self.assertTrue(any("1 out of 2" in line for line in output))


if __name__ == "__main__":
    unittest.main()
