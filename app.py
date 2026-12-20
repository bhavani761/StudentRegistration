
import os
import pymysql

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from database import get_connection, create_table


app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "student_registration_secret"
)


# DEPARTMENTS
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


# DEPARTMENT DETAILS
DEPARTMENT_PAGES = {

    "cse": {
        "name": "Computer Science and Engineering",
        "short": "CSE",
        "icon": "💻",
        "description": "Explore programming, software development, algorithms, databases and modern computing technologies."
    },

    "aiml": {
        "name": "Artificial Intelligence and Machine Learning",
        "short": "AI & ML",
        "icon": "🤖",
        "description": "Explore artificial intelligence, machine learning and intelligent systems."
    },

    "aids": {
        "name": "Artificial Intelligence and Data Science",
        "short": "AI & DS",
        "icon": "📊",
        "description": "Learn data analysis, artificial intelligence and statistics."
    },

    "ise": {
        "name": "Information Science and Engineering",
        "short": "ISE",
        "icon": "🌐",
        "description": "Explore information systems, databases and networking."
    },

    "ece": {
        "name": "Electronics and Communication Engineering",
        "short": "ECE",
        "icon": "📡",
        "description": "Explore electronics and communication systems."
    },

    "eee": {
        "name": "Electrical and Electronics Engineering",
        "short": "EEE",
        "icon": "⚡",
        "description": "Learn electrical systems and power engineering."
    },

    "mechanical": {
        "name": "Mechanical Engineering",
        "short": "ME",
        "icon": "⚙️",
        "description": "Explore manufacturing, mechanical systems and design."
    },

    "civil": {
        "name": "Civil Engineering",
        "short": "CE",
        "icon": "🏗️",
        "description": "Learn structural engineering and construction."
    }
}


# DATABASE INITIALIZATION
try:
    create_table()
    print("MySQL database connected successfully!")

except Exception as e:
    print("Database connection error:", e)


# HOME
@app.route("/")
def home():
    return render_template("index.html")


# ABOUT
@app.route("/about")
def about():
    return render_template("about.html")


# DEPARTMENTS
@app.route("/departments")
def departments():
    return render_template(
        "departments.html",
        departments=DEPARTMENT_PAGES
    )


# DEPARTMENT DETAILS
@app.route("/department/<slug>")
def department_detail(slug):

    department = DEPARTMENT_PAGES.get(slug)

    if not department:
        flash("Department page not found!", "error")
        return redirect(url_for("departments"))

    return render_template(
        "department.html",
        department=department
    )


# ADMISSION
@app.route("/admission")
def admission():
    return render_template("admission.html")


# STUDENT REGISTRATION
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()

        dob = request.form.get("dob", "").strip()
        gender = request.form.get("gender", "").strip()

        department = request.form.get(
            "department", ""
        ).strip()

        tenth_percentage = request.form.get(
            "tenth_percentage", ""
        ).strip()

        puc_college = request.form.get(
            "puc_college", ""
        ).strip()

        puc_stream = request.form.get(
            "puc_stream", ""
        ).strip()

        puc_percentage = request.form.get(
            "puc_percentage", ""
        ).strip()

        category = request.form.get(
            "category", ""
        ).strip()

        nationality = request.form.get(
            "nationality", ""
        ).strip()

        address = request.form.get(
            "address", ""
        ).strip()

        parent_name = request.form.get(
            "parent_name", ""
        ).strip()

        parent_phone = request.form.get(
            "parent_phone", ""
        ).strip()

        kcet_rank = request.form.get(
            "kcet_rank", ""
        ).strip()

        aadhaar_last4 = request.form.get(
            "aadhaar_last4", ""
        ).strip()


        required_fields = [
            name,
            last_name,
            email,
            phone,
            dob,
            gender,
            department,
            tenth_percentage,
            puc_college,
            puc_stream,
            puc_percentage,
            category,
            nationality,
            address,
            parent_name,
            parent_phone
        ]


        if not all(required_fields):

            flash(
                "Please fill all required fields!",
                "error"
            )

            return redirect(url_for("register"))


        try:

            tenth_percentage = float(tenth_percentage)
            puc_percentage = float(puc_percentage)

            if not 0 <= tenth_percentage <= 100:
                raise ValueError

            if not 0 <= puc_percentage <= 100:
                raise ValueError

            if kcet_rank:

                kcet_rank = int(kcet_rank)

                if kcet_rank < 1:
                    raise ValueError

            else:
                kcet_rank = None


            if aadhaar_last4 and (
                len(aadhaar_last4) != 4
                or not aadhaar_last4.isdigit()
            ):

                flash(
                    "Enter exactly 4 digits for Aadhaar last digits.",
                    "error"
                )

                return redirect(url_for("register"))


        except ValueError:

            flash(
                "Check your percentages, KCET rank and Aadhaar last digits.",
                "error"
            )

            return redirect(url_for("register"))


        conn = None

        try:

            conn = get_connection()

            with conn.cursor() as cursor:

                cursor.execute(
                    "SELECT id FROM students WHERE email = %s",
                    (email,)
                )

                if cursor.fetchone():

                    flash(
                        "This email is already registered!",
                        "error"
                    )

                    return redirect(url_for("register"))


                cursor.execute(
                    "SELECT id FROM students WHERE phone = %s",
                    (phone,)
                )

                if cursor.fetchone():

                    flash(
                        "This phone number is already registered!",
                        "error"
                    )

                    return redirect(url_for("register"))


                cursor.execute("""
                    INSERT INTO students (
                        name,
                        last_name,
                        email,
                        phone,
                        dob,
                        gender,
                        department,
                        address,
                        tenth_percentage,
                        puc_college,
                        puc_stream,
                        puc_percentage,
                        category,
                        nationality,
                        parent_name,
                        parent_phone,
                        kcet_rank,
                        aadhaar_last4,
                        usn,
                        semester
                    )

                    VALUES (
                        %s, %s, %s, %s, %s,
                        %s, %s, %s, %s, %s,
                        %s, %s, %s, %s, %s,
                        %s, %s, %s, NULL, NULL
                    )

                """, (
                    name,
                    last_name,
                    email,
                    phone,
                    dob,
                    gender,
                    department,
                    address,
                    tenth_percentage,
                    puc_college,
                    puc_stream,
                    puc_percentage,
                    category,
                    nationality,
                    parent_name,
                    parent_phone,
                    kcet_rank,
                    aadhaar_last4 or None
                ))


            conn.commit()

            flash(
                "Admission registration successful!",
                "success"
            )

            return redirect(url_for("students"))


        except Exception as e:

            if conn:
                conn.rollback()

            print("Registration Error:", repr(e))

            flash(
                "Registration failed. Please try again.",
                "error"
            )

            return redirect(url_for("register"))


        finally:

            if conn:
                conn.close()


    return render_template(
        "register.html",
        departments=DEPARTMENTS
    )


# STUDENT LIST
@app.route("/students")
def students():

    conn = None

    try:

        conn = get_connection()

        with conn.cursor() as cursor:

            cursor.execute("""
                SELECT *
                FROM students
                ORDER BY id ASC
            """)

            student_records = cursor.fetchall()

        print("STUDENT LIST DATABASE: studentdb")
        print("TOTAL STUDENTS:", len(student_records))
        print("STUDENT RECORDS:", student_records)

        return render_template(
            "students.html",
            students=student_records
        )


    except Exception as e:

        print("STUDENT LIST ERROR:", repr(e))

        flash(
            "Unable to load student records.",
            "error"
        )

        return render_template(
            "students.html",
            students=[]
        )


    finally:

        if conn:
            conn.close()


# SEARCH STUDENTS
@app.route("/search", methods=["GET", "POST"])
def search():

    student_records = []
    searched = False

    if request.method == "POST":

        search_value = request.form.get(
            "name", ""
        ).strip()

        searched = True

        conn = None

        try:

            conn = get_connection()

            with conn.cursor() as cursor:

                cursor.execute("""
                    SELECT *
                    FROM students

                    WHERE name LIKE %s
                    OR last_name LIKE %s
                    OR email LIKE %s
                    OR phone LIKE %s

                    ORDER BY id ASC

                """, (
                    f"%{search_value}%",
                    f"%{search_value}%",
                    f"%{search_value}%",
                    f"%{search_value}%"
                ))

                student_records = cursor.fetchall()


        except Exception as e:

            print("Search Error:", repr(e))

            flash(
                "Unable to search students.",
                "error"
            )


        finally:

            if conn:
                conn.close()


    return render_template(
        "search.html",
        students=student_records,
        searched=searched
    )


# SINGLE STUDENT DETAILS
@app.route("/student/<int:student_id>")
def student(student_id):

    conn = None

    try:

        conn = get_connection()

        with conn.cursor() as cursor:

            cursor.execute(
                """
                SELECT *
                FROM students
                WHERE id = %s
                """,
                (student_id,)
            )

            student_record = cursor.fetchone()


        if student_record:

            return render_template(
                "student.html",
                student=student_record
            )


        flash(
            "Student not found!",
            "error"
        )

        return redirect(url_for("students"))


    except Exception as e:

        print("Student View Error:", repr(e))

        flash(
            "Unable to load student details.",
            "error"
        )

        return redirect(url_for("students"))


    finally:

        if conn:
            conn.close()


# CONTACT
@app.route("/contact")
def contact():
    return render_template("contact.html")


# RUN APPLICATION
if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
