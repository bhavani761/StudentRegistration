
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    database_url = os.environ.get("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL environment variable is missing")

    return psycopg2.connect(
        database_url,
        cursor_factory=RealDictCursor,
        sslmode="require"
    )


def create_table():
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    last_name VARCHAR(100),
                    usn VARCHAR(30) UNIQUE,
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
                    kcet_rank INTEGER,
                    aadhaar_last4 VARCHAR(4),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            columns = {
                "last_name": "VARCHAR(100)",
                "tenth_percentage": "DECIMAL(5,2)",
                "parent_name": "VARCHAR(150)",
                "parent_phone": "VARCHAR(15)",
                "kcet_rank": "INTEGER",
                "aadhaar_last4": "VARCHAR(4)",
                "puc_college": "VARCHAR(150)",
                "puc_stream": "VARCHAR(50)",
                "puc_percentage": "DECIMAL(5,2)",
                "gender": "VARCHAR(20)",
                "department": "VARCHAR(100)",
                "address": "TEXT",
                "category": "VARCHAR(30)",
                "nationality": "VARCHAR(50)",
                "semester": "VARCHAR(20)",
                "usn": "VARCHAR(30)"
            }

            for column, data_type in columns.items():
                cursor.execute(f"""
                    ALTER TABLE students
                    ADD COLUMN IF NOT EXISTS {column} {data_type}
                """)

        conn.commit()
        print("PostgreSQL Student Table Updated Successfully!")

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
