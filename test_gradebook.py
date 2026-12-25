import os
import tempfile
import unittest

import gradebook


class GradebookTests(unittest.TestCase):
    def test_add_and_rank(self):
        book = {}
        gradebook.add_mark(book, "riya", 90)
        gradebook.add_mark(book, "aman", 70)
        gradebook.add_mark(book, "aman", 80)
        self.assertEqual(gradebook.ranking(book), [("Riya", 90.0), ("Aman", 75.0)])

    def test_rejects_bad_input(self):
        with self.assertRaises(gradebook.GradebookError):
            gradebook.add_mark({}, "x", 101)
        with self.assertRaises(gradebook.GradebookError):
            gradebook.add_mark({}, "  ", 50)

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "g.json")
            self.assertEqual(gradebook.load(path), {})
            gradebook.save(path, {"A": [1]})
            self.assertEqual(gradebook.load(path), {"A": [1]})
            with open(path, "w") as file:
                file.write("{broken")
            with self.assertRaises(gradebook.GradebookError):
                gradebook.load(path)


if __name__ == "__main__":
    unittest.main()
