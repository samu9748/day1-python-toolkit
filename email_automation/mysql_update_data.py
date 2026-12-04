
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
    UPDATE students
    SET age = %s
    WHERE name = %s
    """

    cursor.execute(query, (24, "Rahul"))
    connection.commit()

    print(cursor.rowcount, "records updated successfully!")

    cursor.close()
    connection.close()

except mysql.connector.Error as error:
    print("Database Error:", error)
