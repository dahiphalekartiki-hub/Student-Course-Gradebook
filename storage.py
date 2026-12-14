
import json
from course import Course


def save_course(course, filename):

    with open(filename, "w") as file:

        json.dump(
            course.to_dict(),
            file,
            indent=4
        )


def load_course(filename):

    with open(filename, "r") as file:

        data = json.load(file)

    return Course.from_dict(data)
