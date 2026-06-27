from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json
import os
import uuid
from datetime import datetime

app = Flask(__name__, static_folder='.')
CORS(app)

DATA_FILE = 'students.json'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def calculate_grade(percentage):
    if percentage >= 90: return 'A+'
    elif percentage >= 80: return 'A'
    elif percentage >= 70: return 'B'
    elif percentage >= 60: return 'C'
    elif percentage >= 50: return 'D'
    else: return 'F'

def calculate_results(student):
    subjects = student.get('subjects', {})
    if not subjects:
        return student
    marks = list(subjects.values())
    total = sum(marks)
    max_total = len(marks) * 100
    percentage = round((total / max_total) * 100, 2)
    grade = calculate_grade(percentage)
    status = 'Pass' if all(m >= 33 for m in marks) and percentage >= 33 else 'Fail'
    student['total'] = total
    student['percentage'] = percentage
    student['grade'] = grade
    student['status'] = status
    return student

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/students', methods=['GET'])
def get_students():
    return jsonify(load_data())

@app.route('/api/students', methods=['POST'])
def add_student():
    data = request.json
    students = load_data()
    if any(s['rollNo'] == data['rollNo'] for s in students):
        return jsonify({'error': 'Roll number already exists'}), 400
    student = {
        'id': str(uuid.uuid4()),
        'name': data['name'],
        'rollNo': data['rollNo'],
        'class': data['class'],
        'subjects': data.get('subjects', {}),
        'createdAt': datetime.now().isoformat()
    }
    student = calculate_results(student)
    students.append(student)
    save_data(students)
    return jsonify(student), 201

@app.route('/api/students/<student_id>', methods=['PUT'])
def update_student(student_id):
    data = request.json
    students = load_data()
    for i, s in enumerate(students):
        if s['id'] == student_id:
            students[i].update({
                'name': data.get('name', s['name']),
                'rollNo': data.get('rollNo', s['rollNo']),
                'class': data.get('class', s['class']),
                'subjects': data.get('subjects', s['subjects'])
            })
            students[i] = calculate_results(students[i])
            save_data(students)
            return jsonify(students[i])
    return jsonify({'error': 'Student not found'}), 404

@app.route('/api/students/<student_id>', methods=['DELETE'])
def delete_student(student_id):
    students = load_data()
    students = [s for s in students if s['id'] != student_id]
    save_data(students)
    return jsonify({'message': 'Deleted successfully'})

@app.route('/api/stats', methods=['GET'])
def get_stats():
    students = load_data()
    if not students:
        return jsonify({'total': 0, 'passed': 0, 'failed': 0, 'avgPercentage': 0})
    passed = sum(1 for s in students if s.get('status') == 'Pass')
    avg = round(sum(s.get('percentage', 0) for s in students) / len(students), 2)
    return jsonify({
        'total': len(students),
        'passed': passed,
        'failed': len(students) - passed,
        'avgPercentage': avg
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)