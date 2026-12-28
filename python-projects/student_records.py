
print("===================================")
print("   RATEMO TECH STUDENT MANAGER")
print("===================================")

students = []


def register_student():
    print("\n--- REGISTER STUDENT ---")

    name = input("Enter student name: ").strip()
    admission = input("Enter admission number: ").strip()
    student_class = input("Enter class: ").strip()

    if not name or not admission or not student_class:
        print("All fields are required!")
        return

    for student in students:
        if student["admission"].lower() == admission.lower():
            print("Admission number already exists!")
            return

    student = {
        "name": name,
        "admission": admission,
        "class": student_class
    }

    students.append(student)

    print("\nStudent registered successfully!")


def view_students():
    print("\n--- REGISTERED STUDENTS ---")

    if not students:
        print("No students registered yet.")
        return

    for number, student in enumerate(students, start=1):
        print(f"\nStudent {number}")
        print(f"Name: {student['name']}")
        print(f"Admission: {student['admission']}")
        print(f"Class: {student['class']}")


def search_student():
    print("\n--- SEARCH STUDENT ---")

    admission = input("Enter admission number: ").strip()

    for student in students:
        if student["admission"].lower() == admission.lower():
            print("\nStudent found!")
            print(f"Name: {student['name']}")
            print(f"Admission: {student['admission']}")
            print(f"Class: {student['class']}")
            return

    print("Student not found.")


def delete_student():
    print("\n--- DELETE STUDENT ---")

    admission = input("Enter admission number: ").strip()

    for student in students:
        if student["admission"].lower() == admission.lower():
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found.")


while True:
    print("\n========== MAIN MENU ==========")
    print("1. Register Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("\nChoose an option: ").strip()

    if choice == "1":
        register_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("\nThank you for using Ratemo Tech!")
        print("Goodbye!")
        break

    else:
        print("\nInvalid choice. Please try again.")
