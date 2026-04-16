from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory student data
students = [
    {"id": 1, "name": "Alice Johnson", "email": "alice@example.com", "department": "Computer Science", "grade": "A"},
    {"id": 2, "name": "Bob Smith", "email": "bob@example.com", "department": "Mathematics", "grade": "B+"},
]

@app.route('/')
def index():
    return render_template('students/list.html', students=students)

@app.route('/add', methods=['GET'])
def add_student_form():
    return render_template('students/form.html', action="Add", student={})

@app.route('/edit/<int:student_id>', methods=['GET'])
def edit_student_form(student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    if student:
        return render_template('students/form.html', action="Edit", student=student)
    return redirect(url_for('index'))

@app.route('/save', methods=['POST'])
def save_student():
    student_id = request.form.get('id')
    name = request.form.get('name')
    email = request.form.get('email')
    department = request.form.get('department')
    grade = request.form.get('grade')
    
    if student_id:  # Edit existing
        student_id = int(student_id)
        student = next((s for s in students if s["id"] == student_id), None)
        if student:
            student.update({
                "name": name,
                "email": email,
                "department": department,
                "grade": grade
            })
    else:  # Add new
        new_id = max([s["id"] for s in students], default=0) + 1
        students.append({
            "id": new_id,
            "name": name,
            "email": email,
            "department": department,
            "grade": grade
        })
    
    return redirect(url_for('index'))

@app.route('/delete/<int:student_id>')
def delete_student(student_id):
    global students
    students = [s for s in students if s["id"] != student_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Running on a different port to avoid conflict with the first app
    app.run(debug=True, port=5001)
