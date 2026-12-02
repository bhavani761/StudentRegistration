import os
import psycopg2

from psycopg2.extras import RealDictCursor


def get_connection():
    database_url = os.environ.get("DATABASE_URL")

    if not database_url:
        raise Exception("DATABASE_URL is not configured in Render")

    return psycopg2.connect(database_url)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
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

    print("PostgreSQL Student Table Created Successfully!")