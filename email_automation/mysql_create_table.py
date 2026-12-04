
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
    CREATE TABLE IF NOT EXISTS students (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        age INT,
        course VARCHAR(100)
    )
    """

    cursor.execute(query)

    print("Students Table Created Successfully!")

    cursor.close()
    connection.close()

except mysql.connector.Error as error:
    print("Database Error:", error)

