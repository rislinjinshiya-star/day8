from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"id": 1, "name": "abu", "age": 20, "college": "amal college", "branch": "Computer Science"},
    {"id": 2, "name": "salimu", "age": 21, "college": "mes mambadam college", "branch": "bcom"},
    {"id": 3, "name": "swafaru", "age": 19, "college": "amal college", "branch": "bvoc logistics"},
    {"id": 4, "name": "falu", "age": 22, "college": "emea college", "branch": "bcom"},
    {"id": 5, "name": "salman", "age": 20, "college": "amal college", "branch": "bvoc mad"}
]

# Get all students
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

# Get student by ID
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    for student in students:
        if student["id"] == id:
            return jsonify(student)
    return jsonify({"message": "Student not found"}), 404

# Add student
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()
    students.append(data)
    return jsonify({"message": "Student added successfully"})

# Search student by name
@app.route('/search-student/<name>', methods=['GET'])
def search_student(name):
    for student in students:
        if student["name"].lower() == name.lower():
            return jsonify(student)
    return jsonify({"message": "Student not found"}), 404

# Delete student
@app.route('/delete-student/<int:id>', methods=['DELETE'])
def delete_student(id):
    for student in students:
        if student["id"] == id:
            students.remove(student)
            return jsonify({"message": "Student deleted successfully"})
    return jsonify({"message": "Student not found"}), 404

# Update student
@app.route('/update-student/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.get_json()

    for student in students:
        if student["id"] == id:
            student["name"] = data.get("name", student["name"])
            student["age"] = data.get("age", student["age"])
            student["college"] = data.get("college", student["college"])
            student["branch"] = data.get("branch", student["branch"])

            return jsonify({
                "message": "Student updated successfully",
                "student": student
            })

    return jsonify({"message": "Student not found"}), 404

# Student count
@app.route('/student-count', methods=['GET'])
def student_count():
    return jsonify({
        "total_students": len(students)
    })

# Filter students by branch
@app.route('/students/branch/<branch>', methods=['GET'])
def get_students_by_branch(branch):
    branch_students = []

    for student in students:
        if student["branch"].lower() == branch.lower():
            branch_students.append(student)

    return jsonify(branch_students)

if __name__ == "__main__":
    app.run(debug=True)