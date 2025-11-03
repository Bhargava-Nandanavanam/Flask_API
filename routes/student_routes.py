# routes/student_routes.py
from flask import Blueprint, jsonify, request
from models import student_model

student_bp = Blueprint("students", __name__)

@student_bp.route("/students", methods=["GET"])
def get_students():
    students = student_model.get_all_students()
    return jsonify(students), 200

@student_bp.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = student_model.get_student_by_id(student_id)
    if not student:
        return jsonify({"message": "Student not found"}), 404
    return jsonify(student), 200

@student_bp.route("/students", methods=["POST"])
def create_student():
    data = request.get_json()
    required_fields = ["name", "age", "grade", "email"]
    if not data or any(f not in data for f in required_fields):
        return jsonify({"error": "Missing required fields"}), 400
    new_id = student_model.add_student(data)
    return jsonify({"id": new_id, **data}), 201

@student_bp.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()
    success = student_model.update_student(student_id, data)
    if not success:
        return jsonify({"message": "Student not found or nothing to update"}), 404
    return jsonify({"message": "Student updated"}), 200

@student_bp.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    success = student_model.delete_student(student_id)
    if not success:
        return jsonify({"message": "Student not found"}), 404
    return jsonify({"message": "Student deleted"}), 200
