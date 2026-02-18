import json
import os
from student import Student

FILE_NAME = "students.json"


def load_students():
    if not os.path.exists(FILE_NAME):
        return {}

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            return data
    except json.JSONDecodeError:
        print("Warning: students.json file is corrupted. Starting fresh.")
        return {}


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students, roll, name, marks):
    if roll in students:
        return False
    student = Student(roll, name, marks)
    students[roll] = student.to_dict()
    save_students(students)
    return True


def delete_student(students, roll):
    if roll in students:
        del students[roll]
        save_students(students)
        return True
    return False


def update_marks(students, roll, new_marks):
    if roll in students:
        students[roll]["marks"] = new_marks
        save_students(students)
        return True
    return False
