
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Temporary storage
students = []
next_id = 1

@app.route("/")
def home():
    return render_template("index.html")


# Get all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)


# Add a student
@app.route("/students", methods=["POST"])
def add_student():
    global next_id

    data = request.get_json()

    student = {
        "id": next_id,
        "name": data["name"],
        "email": data["email"],
        "course": data["course"]
    }

    students.append(student)
    next_id += 1

    return jsonify({
        "message": "Student added successfully",
        "student": student
    }), 201


# Update a student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()

    for student in students:
        if student["id"] == student_id:
            student["name"] = data["name"]
            student["email"] = data["email"]
            student["course"] = data["course"]

            return jsonify({"message": "Student updated successfully"})

    return jsonify({"error": "Student not found"}), 404


# Delete a student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return jsonify({"message": "Student deleted successfully"})

    return jsonify({"error": "Student not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
