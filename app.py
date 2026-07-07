from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DATABASE = "attendance.db"


# ----------------------------
# Database Connection
# ----------------------------
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ----------------------------
# Create Tables
# ----------------------------
def create_tables():
    conn = get_db()
    cursor = conn.cursor()

    # Students Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        register_number TEXT NOT NULL,
        phone TEXT NOT NULL,
        attendance TEXT DEFAULT 'Absent'
    )
    """)

    # Faculty Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS faculty(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()


create_tables()


# ----------------------------
# Home Page
# ----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# ----------------------------
# Student Login
# ----------------------------
@app.route("/student-login")
def student_login():
    return render_template("student-login.html")


# ----------------------------
# Faculty Login
# ----------------------------
@app.route("/faculty-login")
def faculty_login():
    return render_template("faculty-login.html")


# ----------------------------
# Faculty Dashboard
# ----------------------------
@app.route("/dashboard")
def dashboard():

    conn = get_db()

    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        students=students
    )


# ----------------------------
# Add Student
# ----------------------------
@app.route("/add-student", methods=["POST"])
def add_student():

    name = request.form["name"]
    register = request.form["register"]
    phone = request.form["phone"]

    conn = get_db()

    conn.execute(
        """
        INSERT INTO students
        (name, register_number, phone)
        VALUES(?,?,?)
        """,
        (name, register, phone)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))


# ----------------------------
# Toggle Attendance
# ----------------------------
@app.route("/attendance/<int:id>")
def attendance(id):

    conn = get_db()

    student = conn.execute(
        "SELECT attendance FROM students WHERE id=?",
        (id,)
    ).fetchone()

    if student["attendance"] == "Present":

        conn.execute(
            """
            UPDATE students
            SET attendance='Absent'
            WHERE id=?
            """,
            (id,)
        )

    else:

        conn.execute(
            """
            UPDATE students
            SET attendance='Present'
            WHERE id=?
            """,
            (id,)
        )

    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))


# ----------------------------
# Run Server
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)