# Fall-2026-Semester-Project
The Student Result Management System is a web-based application developed to manage student academic results efficiently. It provides an interactive dashboard where users can add, update, search, and delete student records. The system automatically calculates students' percentages, grades, and GPA based on their subject marks.

The application also provides class performance statistics, including total students, class average, pass rate, and average GPA. It includes subject-wise performance analysis and rule-based insights to identify top-performing students and subjects that may need improvement.

### Key Features

- Add and manage student records.
- Select degree programs and subjects.
- Enter and update subject marks.
- Automatically calculate percentage, grade, and GPA.
- Search students by name or roll number.
- Delete student records.
- Display class average and pass rate.
- Show average GPA and subject-wise performance.
- Identify top-performing students.
- Interactive dashboard with 3D visual effects.
- SQLite database for storing student records.

### Technologies Used

- *Frontend:* HTML5, CSS3, JavaScript
- *Backend:* Python 3
- *Database:* SQLite
- *3D Graphics:* Three.js
- *Testing:* Python unittest

### Grading Criteria

| Percentage | Grade | GPA |
|---|---|---|
| 85 and above | A | 4.0 |
| 70–84 | B | 3.0 |
| 60–69 | C | 2.0 |
| 50–59 | D | 1.0 |
| Below 50 | F | 0.0 |

A student receives an overall F if marks in any subject are below 50.

### How to Run the Project

1. Install Python 3.
2. Extract the project ZIP file.
3. Open the project folder in a terminal.
4. Run:
   python main.py
5. Open the application at http://127.0.0.1:8000.
### Run Automated Tests
python -m unittest
### Project Files
- main.py – Python web server and API.
- index.html – Interactive dashboard and frontend.
- database.py – SQLite database operations.
- grading.py – Percentage, grade, and GPA calculations.
- test_project.py – Automated unit tests.
- .gitignore – Git ignored files.

*Instructor:* Muzammil Ur Rehman

*Developed by:* Muhammad Saad Mustafa

*Note:* This project is developed for academic purposes. Performance insights are rule-based and are not official academic results.
