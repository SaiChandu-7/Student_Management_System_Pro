import sqlite3
import pandas as pd
from database import connect_db


# ---------- STUDENT OPERATIONS ----------
def add_student(name, age, email, department):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO students (name, age, email, department)
        VALUES (?, ?, ?, ?)
    """, (name, age, email, department))
    conn.commit()
    conn.close()


def view_students():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    data = cur.fetchall()
    conn.close()
    return data


def delete_student(student_id):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE student_id=?", (student_id,))
    conn.commit()
    conn.close()


# ---------- COURSE OPERATIONS ----------
def add_course(course_name, instructor, credits):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO courses (course_name, instructor, credits)
        VALUES (?, ?, ?)
    """, (course_name, instructor, credits))
    conn.commit()
    conn.close()


def view_courses():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM courses")
    data = cur.fetchall()
    conn.close()
    return data


def delete_course(course_id):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM courses WHERE course_id=?", (course_id,))
    conn.commit()
    conn.close()


# ---------- ENROLLMENT OPERATIONS ----------
def enroll_student(student_id, course_id, grade=None):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO enrollments (student_id, course_id, grade)
        VALUES (?, ?, ?)
    """, (student_id, course_id, grade))
    conn.commit()
    conn.close()


def view_enrollments():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT e.enrollment_id, s.name AS student, c.course_name, e.grade
        FROM enrollments e
        JOIN students s ON e.student_id = s.student_id
        JOIN courses c ON e.course_id = c.course_id
    """)
    data = cur.fetchall()
    conn.close()
    return data


def update_grade(enrollment_id, grade):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        UPDATE enrollments SET grade=? WHERE enrollment_id=?
    """, (grade, enrollment_id))
    conn.commit()
    conn.close()


# ---------- EXPORT TO EXCEL/CSV ----------
def export_data():
    conn = connect_db()
    cur = conn.cursor()

    # Students
    cur.execute("SELECT * FROM students")
    students = cur.fetchall()
    df_students = pd.DataFrame(students, columns=["Student ID", "Name", "Age", "Email", "Department"])
    df_students.to_excel("students.xlsx", index=False)
    df_students.to_csv("students.csv", index=False)

    # Courses
    cur.execute("SELECT * FROM courses")
    courses = cur.fetchall()
    df_courses = pd.DataFrame(courses, columns=["Course ID", "Course Name", "Instructor", "Credits"])
    df_courses.to_excel("courses.xlsx", index=False)
    df_courses.to_csv("courses.csv", index=False)

    # Enrollments
    cur.execute("""
        SELECT e.enrollment_id, s.name, c.course_name, e.grade
        FROM enrollments e
        JOIN students s ON e.student_id = s.student_id
        JOIN courses c ON e.course_id = c.course_id
    """)
    enrollments = cur.fetchall()
    df_enrolls = pd.DataFrame(enrollments, columns=["Enrollment ID", "Student", "Course", "Grade"])
    df_enrolls.to_excel("enrollments.xlsx", index=False)
    df_enrolls.to_csv("enrollments.csv", index=False)

    conn.close()
    print("✅ All data exported to Excel and CSV files!")
