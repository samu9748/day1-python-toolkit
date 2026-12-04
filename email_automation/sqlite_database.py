import sqlite3

connection = sqlite3.connect("internship.db")
cursor = connection.cursor()

# Update Rahul's age
cursor.execute(
    "UPDATE students SET age = ? WHERE name = ?",
    (24, "Rahul")
)

cursor.execute("""
INSERT INTO students (name, age, course)
SELECT 'Priya', 21, 'Full Stack'
WHERE NOT EXISTS (
    SELECT 1 FROM students WHERE name = 'Priya'
)
""")

connection.commit()

print("Student record updated successfully!")

# Display records before deletion
cursor.execute("SELECT * FROM students")

for student in cursor.fetchall():
    print(student)

# Delete Priya's record
cursor.execute(
    "DELETE FROM students WHERE name = ?",
    ("Priya",)
)

connection.commit()

print("\nStudent record deleted successfully!")

# Display records after deletion
cursor.execute("SELECT * FROM students")

for student in cursor.fetchall():
    print(student)

connection.close()