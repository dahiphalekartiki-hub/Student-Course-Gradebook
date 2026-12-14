
import unittest

from student import Student
from course import Course


class TestStudent(unittest.TestCase):

    def test_add_marks(self):

        s = Student("S1", "Asha")
        s.add_marks(80)

        self.assertEqual(s.marks, [80])

    def test_average(self):

        s = Student("S1", "Asha")

        s.add_marks(80)
        s.add_marks(100)

        self.assertEqual(s.calculate_average(), 90)

    def test_grade(self):

        s = Student("S1", "Asha",)
        s.add_marks(95)

        self.assertEqual(s.get_grade(), "A")

    def test_invalid_marks(self):

        s = Student("S1", "Asha")

        with self.assertRaises(ValueError):
            s.add_marks(110)

    def test_empty_average(self):

        s = Student("S1", "Asha")

        self.assertEqual(s.calculate_average(), 0)


class TestCourse(unittest.TestCase):

    def test_add_student(self):

        c = Course("Python")
        s = Student("S1", "Asha")

        c.add_student(s)

        self.assertIn("S1", c.students)


if __name__ == "__main__":
    unittest.main()
