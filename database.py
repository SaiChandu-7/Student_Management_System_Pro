import sqlite3
import random

def connect_db():
    return sqlite3.connect("student_management.db")

def initialize_db():
    conn = connect_db()
    cur = conn.cursor()

    # --- Create Tables ---
    cur.execute('''CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        email TEXT UNIQUE,
        department TEXT
    )''')

    cur.execute('''CREATE TABLE IF NOT EXISTS courses (
        course_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_name TEXT NOT NULL,
        instructor TEXT,
        credits INTEGER
    )''')

    cur.execute('''CREATE TABLE IF NOT EXISTS enrollments (
        enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        course_id INTEGER,
        grade TEXT,
        FOREIGN KEY (student_id) REFERENCES students(student_id),
        FOREIGN KEY (course_id) REFERENCES courses(course_id)
    )''')

    # --- Auto populate data only if empty ---
    cur.execute("SELECT COUNT(*) FROM students")
    if cur.fetchone()[0] == 0:
        print("🧩 Populating sample data...")
        students = [
            ("Ramith", 21, "ramith@gmail.com", "AIML"),
            ("Sai", 22, "sai@gmail.com", "AIDS"),
            ("Chandu", 21, "chandu@gmail.com", "CSE"),
            ("Vaishnav", 20, "vaishnav@gmail.com", "IT"),
            ("Adish", 22, "adish@gmail.com", "AIML"),
            ("Hari", 21, "hari@gmail.com", "AIDS"),
            ("Govind", 23, "govind@gmail.com", "CSE"),
            ("Shijo", 22, "shijo@gmail.com", "IT"),
            ("Sanjay", 21, "sanjay@gmail.com", "AIML"),
            ("Dhanush", 23, "dhanush@gmail.com", "CSE"),
            ("Agile", 22, "agile@gmail.com", "AIDS"),
            ("Kittu", 21, "kittu@gmail.com", "IT"),
            ("Kiran", 22, "kiran@gmail.com", "CSE"),
            ("Hemanth", 20, "hemanth@gmail.com", "AIML"),
            ("Manoh", 21, "manoh@gmail.com", "CSE"),
            ("Ameer", 23, "ameer@gmail.com", "AIDS"),
            ("Nithin", 22, "nithin@gmail.com", "IT"),
            ("Dinesh", 21, "dinesh@gmail.com", "AIML"),
            ("Trinadh", 20, "trinadh@gmail.com", "CSE")
        ]
        cur.executemany("INSERT INTO students (name, age, email, department) VALUES (?, ?, ?, ?)", students)

        courses = [
            ("Python Programming", "Dr. Smith", 4),
            ("Machine Learning", "Prof. Johnson", 3),
            ("Data Science", "Dr. Brown", 3),
            ("Database Systems", "Dr. Miller", 4),
            ("Artificial Intelligence", "Prof. Davis", 4)
        ]
        cur.executemany("INSERT INTO courses (course_name, instructor, credits) VALUES (?, ?, ?)", courses)

        conn.commit()
        print("✅ Sample data inserted successfully!")

    conn.commit()
    conn.close()
