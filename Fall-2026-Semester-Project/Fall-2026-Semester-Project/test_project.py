import unittest

from database import StudentDB
from grading import calculate


class ProjectTests(unittest.TestCase):
    def test_grade(self):
        self.assertEqual(calculate([90, 85, 80]), (85.0, "A", 4.0))
        self.assertEqual(calculate([40, 45, 50])[1], "F")

    def test_one_subject_fail(self):
        self.assertEqual(calculate([95, 95, 40])[1:], ("F", 0.0))

    def test_invalid_marks(self):
        with self.assertRaises(ValueError):
            calculate([101, 50, 50])

    def test_database(self):
        db = StudentDB(":memory:")
        db.save("01", "Ali", "BSCS", {"Calculus": 70})
        db.save("01", "Ali Khan", "BSAI", {"Calculus": 80})
        self.assertEqual(db.search("Khan")[0][3], {"Calculus": 80})
        db.delete("01")
        self.assertEqual(db.search(), [])


if __name__ == "__main__":
    unittest.main()
