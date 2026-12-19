import unittest

from banking_queries import TEST, classify, prompt


class ClassifierTests(unittest.TestCase):
    def test_examples(self):
        for label, examples in TEST.items():
            for question in examples:
                with self.subTest(question=question):
                    self.assertEqual(classify(question), label)

    def test_review(self):
        for question in ["", "Where are branches?", "123"]:
            self.assertEqual(classify(question), "review")
            self.assertEqual(prompt(question), "Send for manual review.")

    def test_prompt_selection(self):
        for question, phrase in [("Lost card", "missing"), ("Transfer pending", "status"),
                                 ("Monthly statement", "date range")]:
            result = prompt(question)
            self.assertIn(question, result)
            self.assertIn(phrase, result)


if __name__ == "__main__":
    unittest.main()
