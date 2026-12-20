
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

# Load local .env file
load_dotenv()


def get_connection():

    database_url = os.environ.get("DATABASE_URL")

    if not database_url:
        raise RuntimeError(
            "DATABASE_URL environment variable is missing"
        )

    return psycopg2.connect(
        database_url,
        cursor_factory=RealDictCursor,
        sslmode="require"
    )


def create_table():

    conn = get_connection()

    try:

        with conn.cursor() as cursor:

            # Create students table if it does not exist
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    last_name VARCHAR(100),
                    usn VARCHAR(30),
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

            # Add missing columns safely
            columns = {
                "last_name": "VARCHAR(100)",
                "usn": "VARCHAR(30)",
                "email": "VARCHAR(100)",
                "phone": "VARCHAR(15)",
                "dob": "DATE",
                "gender": "VARCHAR(20)",
                "department": "VARCHAR(100)",
                "semester": "VARCHAR(20)",
                "address": "TEXT",
                "puc_college": "VARCHAR(150)",
                "puc_stream": "VARCHAR(50)",
                "puc_percentage": "DECIMAL(5,2)",
                "tenth_percentage": "DECIMAL(5,2)",
                "category": "VARCHAR(30)",
                "nationality": "VARCHAR(50)",
                "parent_name": "VARCHAR(150)",
                "parent_phone": "VARCHAR(15)",
                "kcet_rank": "INTEGER",
                "aadhaar_last4": "VARCHAR(4)"
            }

            for column, data_type in columns.items():

                cursor.execute(f"""
                    ALTER TABLE students
                    ADD COLUMN IF NOT EXISTS {column} {data_type}
                """)

            # Allow USN to remain empty during registration
            cursor.execute("""
                ALTER TABLE students
                ALTER COLUMN usn DROP NOT NULL
            """)

        conn.commit()

        print(
            "PostgreSQL Student Table Updated Successfully!"
        )

    except Exception as e:

        conn.rollback()

        print(
            "Database Initialization Error:",
            repr(e)
        )

        raise

    finally:

        conn.close()
