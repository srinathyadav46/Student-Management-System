from data_manager import load_students, add_student, delete_student, update_marks
from utils import clear_screen, get_valid_marks, get_valid_name
from student import Student


def show_menu():
    print("=" * 40)
    print("   STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student Marks")
    print("6. Show Statistics")
    print("7. Exit")


def view_students(students):
    if not students:
        print("No students found.")
        return

    print("-" * 40)
    for roll, details in students.items():
        student = Student(roll, details["name"], details["marks"])
        print(f"Roll Number : {roll}")
        print(f"Name        : {student.name}")
        print(f"Marks       : {student.marks}")
        print(f"Grade       : {student.calculate_grade()}")
        print("-" * 40)


def show_statistics(students):
    if not students:
        print("No students available.")
        return

    marks_list = [details["marks"] for details in students.values()]
    total = len(marks_list)
    average = sum(marks_list) / total
    highest = max(marks_list)
    lowest = min(marks_list)
    pass_count = len([m for m in marks_list if m >= 50])

    print("\nClass Statistics")
    print("-" * 40)
    print(f"Total Students  : {total}")
    print(f"Class Average   : {round(average, 2)}")
    print(f"Highest Marks   : {highest}")
    print(f"Lowest Marks    : {lowest}")
    print(f"Pass Percentage : {round((pass_count/total)*100, 2)}%")
    print("-" * 40)


def main():
    students = load_students()

    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            roll = input("Enter Roll Number: ")
            name = get_valid_name()
            marks = get_valid_marks()

            if add_student(students, roll, name, marks):
                print("Student added successfully.")
            else:
                print("Roll number already exists.")

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            roll = input("Enter Roll Number to search: ")
            if roll in students:
                details = students[roll]
                student = Student(roll, details["name"], details["marks"])
                print("Student Found!")
                print(f"Name  : {student.name}")
                print(f"Marks : {student.marks}")
                print(f"Grade : {student.calculate_grade()}")
            else:
                print("Student not found.")

        elif choice == "4":
            roll = input("Enter Roll Number to delete: ")
            if delete_student(students, roll):
                print("Student deleted successfully.")
            else:
                print("Student not found.")

        elif choice == "5":
            roll = input("Enter Roll Number to update: ")
            if roll in students:
                new_marks = get_valid_marks()
                update_marks(students, roll, new_marks)
                print("Marks updated successfully.")
            else:
                print("Student not found.")

        elif choice == "6":
            show_statistics(students)

        elif choice == "7":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")

        input("\nPress Enter to continue...")
        clear_screen()


if __name__ == "__main__":
    main()
