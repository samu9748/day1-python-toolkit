
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

try:
    connection = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        database="internship_db"
    )

    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, age, course)
    VALUES (%s, %s, %s)
    """

    students = [
        ("Rahul", 22, "Python"),
        ("Amit", 23, "Django"),
        ("Priya", 21, "Full Stack")
    ]

    cursor.executemany(query, students)
    connection.commit()

    print(cursor.rowcount, "students inserted successfully!")

    cursor.close()
    connection.close()

except mysql.connector.Error as error:
    print("Database Error:", error)
