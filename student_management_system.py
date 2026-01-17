
import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cur = conn.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    course TEXT NOT NULL,
    marks INTEGER
)
""")
conn.commit()

def add_student():
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    marks = int(input("Enter Marks: "))
    cur.execute("INSERT INTO students (name, course, marks) VALUES (?, ?, ?)",
                (name, course, marks))
    conn.commit()
    print("Student added successfully!")

def view_students():
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    print("\nID | Name | Course | Marks")
    print("-" * 30)
    for row in rows:
        print(row)

def search_student():
    sid = int(input("Enter Student ID: "))
    cur.execute("SELECT * FROM students WHERE id=?", (sid,))
    row = cur.fetchone()
    if row:
        print(row)
    else:
        print("Student not found!")

def update_student():
    sid = int(input("Enter Student ID to update: "))
    name = input("Enter New Name: ")
    course = input("Enter New Course: ")
    marks = int(input("Enter New Marks: "))
    cur.execute("UPDATE students SET name=?, course=?, marks=? WHERE id=?",
                (name, course, marks, sid))
    conn.commit()
    print("Student updated successfully!")

def delete_student():
    sid = int(input("Enter Student ID to delete: "))
    cur.execute("DELETE FROM students WHERE id=?", (sid,))
    conn.commit()
    print("Student deleted successfully!")

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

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
        print("Exiting... Thank you!")
        break
    else:
        print("Invalid choice! Please try again.")
