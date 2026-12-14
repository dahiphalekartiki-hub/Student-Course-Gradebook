
from student import Student
from course import Course
from storage import save_course, load_course

import os

FILE = "data/course_data.json"


def show_report(course):

    print("\nSTUDENT REPORT")

    for student in course.students.values():

        print("ID:", student.student_id)
        print("Name:", student.name)
        print("Average:", student.calculate_average())
        print("Grade:", student.get_grade())
        print("---------------------")

    print("Class Average:",
          course.calculate_class_average())


def main():

    if os.path.exists(FILE):
        course = load_course(FILE)

    else:
        course = Course("Python Programming")

        students = [
            Student("S001", "Aarav"),
            Student("S002", "Aditi"),
            Student("S003", "Rohan")
        ]

        for student in students:
            course.add_student(student)

        save_course(course, FILE)

    while True:

        print("\nSTUDENT COURSE MANAGEMENT")
        print("1. Show Report")
        print("2. Add Student")
        print("3. Add Marks")
        print("4. Save Data")
        print("5. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                show_report(course)

            elif choice == "2":

                sid = input("Student ID: ")
                name = input("Student Name: ")

                course.add_student(Student(sid, name))
                print("Student added successfully.")

            elif choice == "3":

                sid = input("Student ID: ")
                mark = float(input("Enter marks: "))

                course.add_marks(sid, mark)
                print("Marks added successfully.")

            elif choice == "4":

                save_course(course, FILE)
                print("Data saved successfully.")

            elif choice == "5":

                save_course(course, FILE)
                print("Program closed.")
                break

            else:
                print("Invalid choice.")

        except (ValueError, TypeError, KeyError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
