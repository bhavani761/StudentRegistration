import os
from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection, create_table
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "student_registration_secret"
)

# Department list
DEPARTMENTS = [
    "Computer Science and Engineering",
    "Information Science and Engineering",
    "Artificial Intelligence and Machine Learning",
    "Artificial Intelligence and Data Science",
    "Electronics and Communication Engineering",
    "Electrical and Electronics Engineering",
    "Mechanical Engineering",
    "Civil Engineering",
    "Biotechnology",
    "Chemical Engineering",
    "Automobile Engineering",
    "Aeronautical Engineering",
    "Aerospace Engineering",
    "Biomedical Engineering",
    "Industrial Engineering",
    "Information Technology",
    "Computer Science and Business Systems",
    "Cyber Security",
    "Data Science",
    "Robotics and Automation",
    "Mechatronics Engineering",
    "Mining Engineering",
    "Petroleum Engineering",
    "Environmental Engineering",
    "Other"
]


# Create database table
try:
    create_table()
    print("Database connected successfully!")
except Exception as e:
    print("Database connection error:", e)


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# STUDENT REGISTRATION
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        usn = request.form.get("usn", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        department = request.form.get("department", "")
        semester = request.form.get("semester", "")
        gender = request.form.get("gender", "")
        dob = request.form.get("dob") or None
        address = request.form.get("address", "").strip()

        if not name or not usn:
            flash("Name and USN are required!", "error")
            return redirect(url_for("register"))

        conn = None

        try:
            conn = get_connection()
            cursor = conn.cursor(cursor_factory=RealDictCursor)

            # Check duplicate USN
            cursor.execute(
                "SELECT id FROM students WHERE usn = %s",
                (usn,)
            )

            existing_student = cursor.fetchone()

            if existing_student:
                flash("This USN already exists! Student is already registered.", "error")
                cursor.close()
                conn.close()
                return redirect(url_for("register"))

            # Insert student
            cursor.execute("""
                INSERT INTO students
                (name, usn, email, phone, department,
                 semester, gender, dob, address)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                name,
                usn,
                email,
                phone,
                department,
                semester,
                gender,
                dob,
                address
            ))

            conn.commit()

            cursor.close()
            conn.close()

            flash("Student registered successfully!", "success")
            return redirect(url_for("students"))

        except Exception as e:

            if conn:
                conn.rollback()
                conn.close()

            print("Registration Error:", e)
            flash("Registration failed. Please try again.", "error")

            return redirect(url_for("register"))

    return render_template(
        "register.html",
        departments=DEPARTMENTS
    )


# DISPLAY ALL STUDENTS
@app.route("/students")
def students():

    conn = None

    try:
        conn = get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute("""
            SELECT * FROM students
            ORDER BY id DESC
        """)

        student_records = cursor.fetchall()

        cursor.close()
        conn.close()

        return render_template(
            "students.html",
            students=student_records
        )

    except Exception as e:

        if conn:
            conn.close()

        print("Unable to load students:", e)
        flash("Unable to load students. Please try again.", "error")

        return render_template(
            "students.html",
            students=[]
        )


# SEARCH STUDENTS
@app.route("/search", methods=["GET", "POST"])
def search():

    student_records = []
    searched = False

    if request.method == "POST":

        search_value = request.form.get("name", "").strip()
        searched = True

        conn = None

        try:
            conn = get_connection()
            cursor = conn.cursor(cursor_factory=RealDictCursor)

            cursor.execute("""
                SELECT * FROM students
                WHERE name ILIKE %s OR usn ILIKE %s
                ORDER BY id DESC
            """, (
                f"%{search_value}%",
                f"%{search_value}%"
            ))

            student_records = cursor.fetchall()

            cursor.close()
            conn.close()

        except Exception as e:

            if conn:
                conn.close()

            print("Search Error:", e)
            flash("Unable to search students.", "error")

    return render_template(
        "search.html",
        students=student_records,
        searched=searched
    )


# VIEW SINGLE STUDENT
@app.route("/student/<int:student_id>")
def student(student_id):

    conn = None

    try:
        conn = get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute(
            "SELECT * FROM students WHERE id = %s",
            (student_id,)
        )

        student_record = cursor.fetchone()

        cursor.close()
        conn.close()

        if student_record:
            return render_template(
                "student.html",
                student=student_record
            )

        flash("Student not found!", "error")
        return redirect(url_for("students"))

    except Exception as e:

        if conn:
            conn.close()

        print("Student View Error:", e)
        flash("Unable to load student details.", "error")
        return redirect(url_for("students"))


if __name__ == "__main__":
    app.run(debug=True)