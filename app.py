from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection

app = Flask(__name__)
app.secret_key = "student_management_secret"


# ALL ENGINEERING DEPARTMENTS

DEPARTMENTS = [
    "Computer Science and Engineering (CSE)",
    "Information Science and Engineering (ISE)",
    "Electronics and Communication Engineering (ECE)",
    "Electrical and Electronics Engineering (EEE)",
    "Mechanical Engineering (ME)",
    "Civil Engineering (CE)",
    "Artificial Intelligence and Machine Learning (AIML)",
    "Artificial Intelligence and Data Science (AI&DS)",
    "Computer Science and Business Systems (CSBS)",
    "Computer Science and Design (CSD)",
    "Cyber Security",
    "Data Science",
    "Computer Engineering",
    "Biotechnology Engineering",
    "Chemical Engineering",
    "Aeronautical Engineering",
    "Automobile Engineering",
    "Biomedical Engineering",
    "Mechatronics Engineering",
    "Robotics and Automation",
    "Information Technology (IT)",
    "Mining Engineering",
    "Agricultural Engineering",
    "Environmental Engineering",
    "Industrial Engineering"
]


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
        dob = request.form.get("dob", "")
        address = request.form.get("address", "").strip()

        if not name or not usn:
            flash("Name and USN are required!", "error")
            return redirect(url_for("register"))

        conn = None
        cursor = None

        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)

            # CHECK DUPLICATE USN

            cursor.execute(
                "SELECT * FROM students WHERE usn = %s",
                (usn,)
            )

            existing_student = cursor.fetchone()

            if existing_student:
                flash("This USN already exists!", "error")

            else:

                cursor.execute(
                    """
                    INSERT INTO students
                    (name, usn, email, phone, department,
                     semester, gender, dob, address)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        name,
                        usn,
                        email,
                        phone,
                        department,
                        semester,
                        gender,
                        dob,
                        address
                    )
                )

                conn.commit()

                flash("Student Registered Successfully!", "success")

        except Exception as e:

            if conn:
                conn.rollback()

            flash(f"Registration Error: {e}", "error")

        finally:

            if cursor:
                cursor.close()

            if conn:
                conn.close()

        return redirect(url_for("register"))

    return render_template(
        "register.html",
        departments=DEPARTMENTS
    )


# SEARCH STUDENT BY NAME OR USN

@app.route("/search", methods=["GET", "POST"])
def search():

    students_list = []
    searched = False

    if request.method == "POST":

        searched = True

        search_value = request.form.get("name", "").strip()

        if search_value:

            conn = None
            cursor = None

            try:
                conn = get_connection()
                cursor = conn.cursor(dictionary=True)

                cursor.execute(
                    """
                    SELECT * FROM students
                    WHERE name LIKE %s OR usn LIKE %s
                    """,
                    (
                        "%" + search_value + "%",
                        "%" + search_value + "%"
                    )
                )

                students_list = cursor.fetchall()

            except Exception as e:

                flash(f"Search Error: {e}", "error")

            finally:

                if cursor:
                    cursor.close()

                if conn:
                    conn.close()

    return render_template(
        "search.html",
        students=students_list,
        searched=searched
    )


# DISPLAY ALL STUDENTS

@app.route("/students")
def students():

    students_list = []

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM students ORDER BY id DESC")

        students_list = cursor.fetchall()

    except Exception as e:

        flash(f"Unable to load students: {e}", "error")

    finally:

        if cursor:
            cursor.close()

        if conn:
            conn.close()

    return render_template(
        "students.html",
        students=students_list
    )


# RUN FLASK APPLICATION

if __name__ == "__main__":
    app.run(debug=True)