import random
from database import connect_db

def seed_data():
    conn = connect_db()
    cur = conn.cursor()

    # ---------- Students ----------
    students = [
        ("Ramith", 21, "ramith@example.com", "AIML"),
        ("Sai", 22, "sai@example.com", "CSE"),
        ("Chandu", 21, "chandu@example.com", "IT"),
        ("Vaishnav", 22, "vaishnav@example.com", "AIDS"),
        ("Adish", 23, "adish@example.com", "AIML"),
        ("Hari", 21, "hari@example.com", "CSE"),
        ("Govind", 22, "govind@example.com", "AIDS"),
        ("Shijo", 21, "shijo@example.com", "IT"),
        ("Sanjay", 22, "sanjay@example.com", "AIML"),
        ("Dhanush", 21, "dhanush@example.com", "CSE"),
        ("Agile", 23, "agile@example.com", "AIDS"),
        ("Kittu", 22, "kittu@example.com", "AIML"),
        ("Kiran", 21, "kiran@example.com", "CSE"),
        ("Hemanth", 23, "hemanth@example.com", "IT"),
        ("Manoh", 22, "manoh@example.com", "AIDS"),
        ("Ameer", 21, "ameer@example.com", "CSE"),
        ("Nithin", 22, "nithin@example.com", "AIML"),
        ("Dinesh", 21, "dinesh@example.com", "CSE"),
        ("Trinadh", 22, "trinadh@example.com", "IT"),
        ("Ravi", 23, "ravi@example.com", "AIDS"),
    ]

    cur.executemany("INSERT INTO students (name, age, email, department) VALUES (?, ?, ?, ?)", students)

    # ---------- Courses ----------
    courses = [
        ("Python Programming", "Dr. Smith", 4),
        ("Machine Learning", "Dr. Jane", 3),
        ("Database Systems", "Prof. Rao", 3),
        ("Artificial Intelligence", "Dr. Meena", 4),
        ("Web Development", "Prof. Ankit", 2),
    ]

    cur.executemany("INSERT INTO courses (course_name, instructor, credits) VALUES (?, ?, ?)", courses)

    # ---------- Random Enrollments ----------
    student_ids = list(range(1, len(students) + 1))
    course_ids = list(range(1, len(courses) + 1))
    grades = ["A", "B", "C", "A+", "B+", "O", "S"]

    enrollments = []
    for sid in student_ids:
        for _ in range(random.randint(1, 3)):
            cid = random.choice(course_ids)
            grade = random.choice(grades)
            enrollments.append((sid, cid, grade))

    cur.executemany("INSERT INTO enrollments (student_id, course_id, grade) VALUES (?, ?, ?)", enrollments)

    conn.commit()
    conn.close()
    print("✅ Database successfully seeded with 20 students, 5 courses, and random enrollments!")

if __name__ == "__main__":
    seed_data()
