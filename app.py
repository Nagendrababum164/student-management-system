
from flask import Flask, render_template, request, jsonify
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


# Database connection
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT", 3306))
    )


@app.route("/")
def home():
    return render_template("index.html")


# Get all students
@app.route("/students", methods=["GET"])
def get_students():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT id, name, email, course FROM students ORDER BY id"
        )
        students = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify(students)

    except mysql.connector.Error as e:
        return jsonify({"error": "Database operation failed"}), 500


# Add a student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)",
            (data["name"], data["email"], data["course"])
        )

        conn.commit()
        student_id = cursor.lastrowid

        cursor.close()
        conn.close()

        return jsonify({
            "message": "Student added successfully",
            "id": student_id
        }), 201

    except mysql.connector.Error:
        return jsonify({"error": "Could not add student. Check the input and database connection."}), 500


# Update a student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            """UPDATE students
               SET name = %s, email = %s, course = %s
               WHERE id = %s""",
            (data["name"], data["email"], data["course"], student_id)
        )

        conn.commit()
        updated = cursor.rowcount

        cursor.close()
        conn.close()

        if updated == 0:
            return jsonify({"error": "Student not found"}), 404

        return jsonify({"message": "Student updated successfully"})

    except mysql.connector.Error:
        return jsonify({"error": "Could not update student"}), 500


# Delete a student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM students WHERE id = %s",
            (student_id,)
        )

        conn.commit()
        deleted = cursor.rowcount

        cursor.close()
        conn.close()

        if deleted == 0:
            return jsonify({"error": "Student not found"}), 404

        return jsonify({"message": "Student deleted successfully"})

    except mysql.connector.Error:
        return jsonify({"error": "Could not delete student"}), 500


if __name__ == "__main__":
    app.run(debug=True)
