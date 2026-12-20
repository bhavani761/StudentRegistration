import os
import pymysql
from pymysql.cursors import DictCursor


def get_connection():
    return pymysql.connect(
        host=os.environ.get("MYSQL_HOST", "localhost"),
        port=int(os.environ.get("MYSQL_PORT", 3306)),
        user=os.environ.get("MYSQL_USER", "root"),
        password=os.environ.get("MYSQL_PASSWORD", ""),
        database=os.environ.get("MYSQL_DATABASE", "studentdb"),
        cursorclass=DictCursor,
        charset="utf8mb4",
        autocommit=False
    )


def create_table():
    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    last_name VARCHAR(100),
                    usn VARCHAR(30) UNIQUE NULL,
                    email VARCHAR(100) NOT NULL,
                    phone VARCHAR(15) NOT NULL,
                    dob DATE NOT NULL,
                    gender VARCHAR(20),
                    department VARCHAR(100),
                    semester VARCHAR(20),
                    address TEXT,
                    puc_college VARCHAR(150),
                    puc_stream VARCHAR(50),
                    puc_percentage DECIMAL(5,2),
                    tenth_percentage DECIMAL(5,2),
                    category VARCHAR(30),
                    nationality VARCHAR(50),
                    parent_name VARCHAR(150),
                    parent_phone VARCHAR(15),
                    kcet_rank INT NULL,
                    aadhaar_last4 VARCHAR(4) NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Add missing columns to an existing table
            columns = {
                "last_name": "VARCHAR(100)",
                "tenth_percentage": "DECIMAL(5,2)",
                "parent_name": "VARCHAR(150)",
                "parent_phone": "VARCHAR(15)",
                "kcet_rank": "INT NULL",
                "aadhaar_last4": "VARCHAR(4) NULL"
            }

            for column, data_type in columns.items():
                cursor.execute("""
                    SELECT COUNT(*) AS total
                    FROM INFORMATION_SCHEMA.COLUMNS
                    WHERE TABLE_SCHEMA = DATABASE()
                    AND TABLE_NAME = 'students'
                    AND COLUMN_NAME = %s
                """, (column,))

                if cursor.fetchone()["total"] == 0:
                    cursor.execute(
                        f"ALTER TABLE students ADD COLUMN {column} {data_type}"
                    )

        conn.commit()
        print("MySQL Student Table Ready Successfully!")

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()