
class Student:

    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.marks = []

    def add_marks(self, mark):
        if not isinstance(mark, (int, float)) or isinstance(mark, bool):
            raise TypeError("Marks must be numbers.")

        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100.")

        self.marks.append(mark)

    def calculate_average(self):
        if len(self.marks) == 0:
            return 0

        return sum(self.marks) / len(self.marks)

    def get_grade(self):

        average = self.calculate_average()

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "marks": self.marks
        }

    @classmethod
    def from_dict(cls, data):
        student = cls(data["student_id"], data["name"])

        for mark in data["marks"]:
            student.add_marks(mark)

        return student

