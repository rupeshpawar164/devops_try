
from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"id": 1, "name": "Rupesh"},
    {"id": 2, "name": "Amit"}
]


# GET all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students), 200


# GET student by ID
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return jsonify(student), 200

    return jsonify({"message": "Student not found"}), 404


# POST new student
@app.route("/students", methods=["POST"])
def add_student():

    data = request.get_json()

    new_student = {
        "id": len(students) + 1,
        "name": data["name"]
    }

    students.append(new_student)

    return jsonify(new_student), 201


if __name__ == "__main__":
    app.run(debug=True)
