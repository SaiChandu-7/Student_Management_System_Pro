from database import initialize_db
import operations
from tabulate import tabulate

# ---------- ADMIN LOGIN ----------
def login():
    print("========================================")
    print("🔐  ADMIN LOGIN")
    print("========================================")
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == "admin" and password == "admin123":
        print("✅ Login successful!\n")
        return True
    else:
        print("❌ Invalid credentials! Exiting...")
        return False


# ---------- MENU ----------
def show_menu():
    print("\n" + "=" * 45)
    print("🎓 STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Add Course")
    print("5. View Courses")
    print("6. Delete Course")
    print("7. Enroll Student")
    print("8. View Enrollments")
    print("9. Update Grade")
    print("10. Export All Data to Excel/CSV")
    print("0. Exit")
    print("=" * 45)


# ---------- MAIN FUNCTION ----------
def main():
    if not login():
        return  # Exit if login fails

    initialize_db()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            name = input("Enter student name: ").strip()
            try:
                age = int(input("Enter age: "))
            except ValueError:
                print("⚠️ Age must be a number!")
                continue
            email = input("Enter email: ").strip()
            dept = input("Enter department (e.g., CSE, AIML, IT): ").strip()
            operations.add_student(name, age, email, dept)
            print("✅ Student added successfully!")

        elif choice == '2':
            students = operations.view_students()
            if students:
                print("\n--- Students ---")
                print(tabulate(students, headers=["ID", "Name", "Age", "Email", "Department"], tablefmt="fancy_grid"))
            else:
                print("⚠️ No students found in the database.")

        elif choice == '3':
            try:
                sid = int(input("Enter Student ID to delete: "))
                operations.delete_student(sid)
                print("🗑️ Student deleted!")
            except ValueError:
                print("⚠️ Invalid Student ID.")

        elif choice == '4':
            cname = input("Enter course name: ").strip()
            inst = input("Enter instructor: ").strip()
            try:
                credits = int(input("Enter credits: "))
            except ValueError:
                print("⚠️ Credits must be a number.")
                continue
            operations.add_course(cname, inst, credits)
            print("✅ Course added successfully!")

        elif choice == '5':
            courses = operations.view_courses()
            if courses:
                print("\n--- Courses ---")
                print(tabulate(courses, headers=["ID", "Course Name", "Instructor", "Credits"], tablefmt="fancy_grid"))
            else:
                print("⚠️ No courses found in the database.")

        elif choice == '6':
            try:
                cid = int(input("Enter Course ID to delete: "))
                operations.delete_course(cid)
                print("🗑️ Course deleted!")
            except ValueError:
                print("⚠️ Invalid Course ID.")

        elif choice == '7':
            try:
                sid = int(input("Enter Student ID: "))
                cid = int(input("Enter Course ID: "))
            except ValueError:
                print("⚠️ IDs must be numbers!")
                continue
            grade = input("Enter grade (optional): ").strip() or None
            operations.enroll_student(sid, cid, grade)
            print("✅ Enrollment added successfully!")

        elif choice == '8':
            enrolls = operations.view_enrollments()
            if enrolls:
                print("\n--- Enrollments ---")
                print(tabulate(enrolls, headers=["Enroll ID", "Student", "Course", "Grade"], tablefmt="fancy_grid"))
            else:
                print("⚠️ No enrollments found.")

        elif choice == '9':
            try:
                eid = int(input("Enter Enrollment ID: "))
            except ValueError:
                print("⚠️ Enrollment ID must be a number.")
                continue
            grade = input("Enter new grade: ").strip()
            operations.update_grade(eid, grade)
            print("✅ Grade updated successfully!")

        elif choice == '10':
            operations.export_data()

        elif choice == '0':
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("⚠️ Invalid choice. Please try again!")


if __name__ == "__main__":
    main()
