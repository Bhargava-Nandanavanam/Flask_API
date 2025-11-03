# models/student_model.py
from database.db_connection import get_connection

def get_all_students():
    conn = get_connection()
    if not conn:
        return None
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def get_student_by_id(student_id):
    conn = get_connection()
    if not conn:
        return None
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row

def add_student(data):
    conn = get_connection()
    if not conn:
        return None
    cursor = conn.cursor()
    query = "INSERT INTO students (name, age, grade, email) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (data["name"], data["age"], data["grade"], data["email"]))
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id

def update_student(student_id, data):
    conn = get_connection()
    if not conn:
        return None
    cursor = conn.cursor()
    fields = []
    values = []

    for key in ["name", "age", "grade", "email"]:
        if key in data:
            fields.append(f"{key} = %s")
            values.append(data[key])

    if not fields:
        return False

    values.append(student_id)
    query = f"UPDATE students SET {', '.join(fields)} WHERE id = %s"
    cursor.execute(query, tuple(values))
    conn.commit()
    success = cursor.rowcount > 0
    cursor.close()
    conn.close()
    return success

def delete_student(student_id):
    conn = get_connection()
    if not conn:
        return None
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
    conn.commit()
    success = cursor.rowcount > 0
    cursor.close()
    conn.close()
    return success
