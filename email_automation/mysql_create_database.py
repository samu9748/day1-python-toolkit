
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

try:
    connection = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        port=int(os.getenv("MYSQL_PORT", "3306"))
    )

    cursor = connection.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS internship_db")

    print("Database Created Successfully!")

    cursor.close()
    connection.close()

except mysql.connector.Error as error:
    print("Error:", error)
