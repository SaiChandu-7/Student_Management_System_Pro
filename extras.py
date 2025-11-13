import sqlite3
import csv

# Helper function to connect to the database
def connect_db():
    return sqlite3.connect("student_management.db")

# 🔍 1. Search student by name
def search_student_by_name(keyword):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + keyword + '%',))
    result = cur.fetchall()
    conn.close()
    return result

# 🔍 2. Search courses by instructor
def search_course_by_instructor(keyword):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM courses WHERE instructor LIKE ?", ('%' + keyword + '%',))
    result = cur.fetchall()
    conn.close()
    return result

# 📊 3. Student count per department
def student_count_per_department():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT department, COUNT(*) FROM students GROUP BY department")
    result = cur.fetchall()
    conn.close()
    return result

# ⭐ 4. Most popular courses (by enrollment count)
def popular_courses():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT c.name, COUNT(e.enrollment_id) AS total_enrollments
        FROM courses c
        LEFT JOIN enrollments e ON c.course_id = e.course_id
        GROUP BY c.course_id
        ORDER BY total_enrollments DESC
    """)
    result = cur.fetchall()
    conn.close()
    return result

# 📤 5. Export any table to CSV file
def export_table_to_csv(table_name, filename):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {table_name}")
    rows = cur.fetchall()
    headers = [description[0] for description in cur.description]
    conn.close()

    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

    print(f"✅ Table '{table_name}' exported successfully to {filename}!")
