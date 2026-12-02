
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="bhavani1234",
        database="StudentDB"
    )


def create_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            usn VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(100),
            phone VARCHAR(20),
            department VARCHAR(100),
            semester VARCHAR(20),
            gender VARCHAR(20),
            dob DATE,
            address TEXT
        )
    """)

    conn.commit()

    cursor.close()
    conn.close()

    print("Student Table Created Successfully!")


if __name__ == "__main__":
    create_table()
