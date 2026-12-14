
class Course:

    def __init__(self, course_name):
        self.course_name = course_name
        self.students = {}

    def add_student(self, student):

        if student.student_id in self.students:
            raise ValueError("Student already exists.")

        self.students[student.student_id] = student

    def add_marks(self, student_id, mark):

        if student_id not in self.students:
            raise KeyError("Student not found.")

        self.students[student_id].add_marks(mark)

    def calculate_average(self, student_id):

        if student_id not in self.students:
            raise KeyError("Student not found.")

        return self.students[student_id].calculate_average()

    def calculate_class_average(self):

        averages = [
            s.calculate_average()
            for s in self.students.values()
            if s.marks
        ]

        if not averages:
            return 0

        return sum(averages) / len(averages)

    def to_dict(self):

        return {
            "course_name": self.course_name,
            "students": [
                s.to_dict() for s in self.students.values()
            ]
        }

    @classmethod
    def from_dict(cls, data):

        course = cls(data["course_name"])

        from student import Student

        for student_data in data["students"]:
            student = Student.from_dict(student_data)
            course.add_student(student)

        return course
