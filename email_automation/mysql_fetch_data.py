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

    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    print("Student Records:")

    for student in records:
        print(student)

    cursor.close()
    connection.close()

except mysql.connector.Error as error:
    print("Database Error:", error)
