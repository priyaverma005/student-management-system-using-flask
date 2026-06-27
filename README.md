# Student Result Management System

A simple web-based student result management system built with Python Flask (backend) and HTML/CSS/JS (frontend).

## Features
- Add, edit, delete student records
- 6 subjects: Mathematics, Science, English, Hindi, Social Science, Computer Science
- Auto-calculate total, percentage, grade (A+ to F), pass/fail status
- Dashboard stats: total students, passed, failed, avg percentage
- Search by name or roll number
- View detailed result card per student
- Data saved to `students.json` (persistent)

## Grading System
| Percentage | Grade |
|------------|-------|
| 90-100     | A+    |
| 80-89      | A     |
| 70-79      | B     |
| 60-69      | C     |
| 50-59      | D     |
| Below 50   | F     |

Pass condition: Minimum 33 marks in each subject AND 33% overall.

## Setup & Run

1. Install dependencies:
```
pip install flask flask-cors
```

2. Run the Flask server:
```
python app.py
```

3. Open browser and visit:
```
http://localhost:5000
```

## Files
- `app.py` — Flask backend with REST API
- `index.html` — Frontend UI
- `students.json` — Auto-created data file
- `requirements.txt` — Python dependencies
