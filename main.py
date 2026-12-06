
# Project: Collection Manipulator
# Python - Data Science
# Student Data Organizer

from datetime import datetime

students = []


# Function to Add Student
def add_student():

    print("\n--- Add Student ---")

    student_id = input("Enter Student ID: ")

    # Check duplicate ID
    for student in students:
        if student["identity"][0] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")

    age = int(input("Enter Age: "))

    grade = input("Enter Grade: ")

    dob = input("Enter Date of Birth (YYYY-MM-DD): ")

    # Validate date
    datetime.strptime(dob, "%Y-%m-%d")

    subjects = input("Enter Subjects (comma separated): ")

    # Convert subjects into a Set
    subject_set = set(
        sub.strip().title()
        for sub in subjects.split(",")
        if sub.strip()
    )

    # Tuple for immutable information
    identity = (student_id, dob)

    # Dictionary for student details
    student = {
        "identity": identity,
        "name": name,
        "age": age,
        "grade": grade,
        "subjects": subject_set
    }

    # Add dictionary to List
    students.append(student)

    print("\nStudent added successfully!")


# Function to Display All Students
def display_students():

    print("\n--- All Student Records ---")

    if not students:
        print("No student records found!")
        return

    for student in students:

        print("\nStudent ID:", student["identity"][0])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Grade:", student["grade"])
        print("Date of Birth:", student["identity"][1])
        print("Subjects:", ", ".join(sorted(student["subjects"])))


# Function to Update Student
def update_student():

    print("\n--- Update Student ---")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["identity"][0] == student_id:

            print("Leave blank to keep old information.")

            name = input("Enter New Name: ")
            if name:
                student["name"] = name

            age = input("Enter New Age: ")
            if age:
                student["age"] = int(age)

            grade = input("Enter New Grade: ")
            if grade:
                student["grade"] = grade

            subjects = input("Enter New Subjects: ")

            if subjects:
                student["subjects"] = set(
                    sub.strip().title()
                    for sub in subjects.split(",")
                    if sub.strip()
                )

            print("Student information updated!")
            return

    print("Student not found!")


# Function to Delete Student
def delete_student():

    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["identity"][0] == student_id:

            students.remove(student)

            print("Student deleted successfully!")
            return

    print("Student not found!")


# Function to Display Unique Subjects
def display_subjects():

    print("\n--- Unique Subjects ---")

    unique_subjects = set()

    for student in students:
        unique_subjects.update(student["subjects"])

    if unique_subjects:
        for subject in sorted(unique_subjects):
            print("-", subject)
    else:
        print("No subjects available!")


# Main Menu
def main():

    print("================================")
    print("   STUDENT DATA ORGANIZER")
    print("   COLLECTION MANIPULATOR")
    print("================================")

    while True:

        print("\nSelect an Option:")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Update Student Information")
        print("4. Delete Student")
        print("5. Display Unique Subjects")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ")

        try:

            if choice == "1":
                add_student()

            elif choice == "2":
                display_students()

            elif choice == "3":
                update_student()

            elif choice == "4":
                delete_student()

            elif choice == "5":
                display_subjects()

            elif choice == "6":
                print("\nThank you for using Student Data Organizer!")
                print("Program Exited Successfully.")
                break

            else:
                print("Invalid Choice! Please try again.")

        except ValueError:
            print("Invalid input! Please enter correct values.")

        except Exception as e:
            print("Error:", e)


# Run Program
if __name__ == "__main__":
    main()
