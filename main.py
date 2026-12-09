
# Project: Collection Manipulator
# Python - Data Science
# Student Data Organizer

from datetime import datetime

students = []

while True:

    print("\n================================")
    print("     STUDENT DATA ORGANIZER")
    print("      COLLECTION MANIPULATOR")
    print("================================")

    print("\n1. Add Student")
    print("2. Display All Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display Unique Subjects")
    print("6. Exit")

    choice = input("\nEnter Your Choice: ")

    # 1. Add Student
    if choice == "1":

        print("\n--- Add Student ---")

        student_id = input("Enter Student ID: ")

        duplicate = False

        for student in students:
            if student["identity"][0] == student_id:
                duplicate = True

        if duplicate:
            print("Student ID Already Exists!")

        else:

            name = input("Enter Student Name: ")
            age = int(input("Enter Age: "))
            grade = input("Enter Grade: ")

            dob = input("Enter Date of Birth (YYYY-MM-DD): ")

          

            subjects = input("Enter Subjects (comma separated): ")

            subject_set = set(
                sub.strip().title()
                for sub in subjects.split(",")
                if sub.strip()
            )

            identity = (student_id, dob)

            student = {
                "identity": identity,
                "name": name,
                "age": age,
                "grade": grade,
                "subjects": subject_set
            }

            students.append(student)

            print("\nStudent Added Successfully!")

    # 2. Display All Students
    elif choice == "2":

        print("\n--- All Student Records ---")

        if len(students) == 0:

            print("No Student Records Found!")

        else:

            for student in students:

                print("\nStudent ID:", student["identity"][0])
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Grade:", student["grade"])
                print("Date of Birth:", student["identity"][1])
                print("Subjects:", ", ".join(sorted(student["subjects"])))

    # 3. Update Student
    elif choice == "3":

        print("\n--- Update Student ---")

        student_id = input("Enter Student ID: ")

        found = False

        for student in students:

            if student["identity"][0] == student_id:

                found = True

                print("Leave Blank To Keep Old Information.")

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

                print("\nStudent Updated Successfully!")

        if not found:
            print("Student Not Found!")

    # 4. Delete Student
    elif choice == "4":

        print("\n--- Delete Student ---")

        student_id = input("Enter Student ID: ")

        found = False

        for student in students:

            if student["identity"][0] == student_id:

                students.remove(student)

                found = True

                print("Student Deleted Successfully!")

                break

        if not found:
            print("Student Not Found!")

    # 5. Display Unique Subjects
    elif choice == "5":

        print("\n--- Unique Subjects ---")

        unique_subjects = set()

        for student in students:

            unique_subjects.update(student["subjects"])

        if len(unique_subjects) == 0:

            print("No Subjects Available!")

        else:

            for subject in sorted(unique_subjects):

                print("-", subject)

    # 6. Exit
    elif choice == "6":

        print("\nThank You For Using Student Data Organizer!")
        print("Program Exited Successfully.")

        break

    else:

        print("\nInvalid Choice! Please Try Again.")
