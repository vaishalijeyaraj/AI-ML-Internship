import csv
import os

FILE_NAME = "students.txt"


# --------------------------------
# Create file if it doesn't exist
# --------------------------------
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age", "Course", "Marks"])


# --------------------------------
# Read all student records
# --------------------------------
def load_students():
    create_file()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        students = list(reader)

    return students


# --------------------------------
# Save all student records
# --------------------------------
def save_students(students):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["ID", "Name", "Age", "Course", "Marks"]
        )

        writer.writeheader()
        writer.writerows(students)


# --------------------------------
# Add a student
# --------------------------------
def add_student():
    students = load_students()

    student_id = input("Enter Student ID: ").strip()

    # Check if ID already exists
    for student in students:
        if student["ID"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()

    try:
        age = int(input("Enter Student Age: "))
        marks = float(input("Enter Student Marks: "))
    except ValueError:
        print("Age must be an integer and marks must be a number.")
        return

    if age <= 0:
        print("Age must be greater than 0.")
        return

    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100.")
        return

    course = input("Enter Course: ").strip()

    student = {
        "ID": student_id,
        "Name": name,
        "Age": age,
        "Course": course,
        "Marks": marks
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


# --------------------------------
# View all students
# --------------------------------
def view_students():
    students = load_students()

    if not students:
        print("No student records found.")
        return

    print("\n========== STUDENT RECORDS ==========")

    for student in students:
        print(f"\nID     : {student['ID']}")
        print(f"Name   : {student['Name']}")
        print(f"Age    : {student['Age']}")
        print(f"Course : {student['Course']}")
        print(f"Marks  : {student['Marks']}")

    print("\n==================================")


# --------------------------------
# Search a student
# --------------------------------
def search_student():
    students = load_students()

    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["ID"] == student_id:
            print("\nStudent Found!")
            print(f"ID     : {student['ID']}")
            print(f"Name   : {student['Name']}")
            print(f"Age    : {student['Age']}")
            print(f"Course : {student['Course']}")
            print(f"Marks  : {student['Marks']}")
            return

    print("Student not found.")


# --------------------------------
# Update a student
# --------------------------------
def update_student():
    students = load_students()

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["ID"] == student_id:

            print("\nStudent Found!")
            print("Enter the new details:")

            name = input("Enter New Name: ").strip()

            try:
                age = int(input("Enter New Age: "))
                marks = float(input("Enter New Marks: "))
            except ValueError:
                print("Invalid age or marks.")
                return

            if age <= 0:
                print("Age must be greater than 0.")
                return

            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100.")
                return

            course = input("Enter New Course: ").strip()

            student["Name"] = name
            student["Age"] = age
            student["Course"] = course
            student["Marks"] = marks

            save_students(students)

            print("Student record updated successfully!")
            return

    print("Student not found.")


# --------------------------------
# Delete a student
# --------------------------------
def delete_student():
    students = load_students()

    student_id = input("Enter Student ID to delete: ").strip()

    for student in students:
        if student["ID"] == student_id:

            students.remove(student)
            save_students(students)

            print("Student deleted successfully!")
            return

    print("Student not found.")


# --------------------------------
# Main menu
# --------------------------------
def main():
    create_file()

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Exiting Student Record System...")
            break

        else:
            print("Invalid choice! Please select from 1 to 6.")


# --------------------------------
# Program entry point
# --------------------------------
if __name__ == "__main__":
    main()