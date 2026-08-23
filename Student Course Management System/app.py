from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Hare@krishna12",
        database="student_course_db"
    )

# HOME PAGE (Display Students)
@app.route('/')
def home():
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    cursor.close()
    connection.close()
    return render_template("home.html", students=students)


# ADD STUDENT
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        student_name = request.form['student_name']
        course = request.form['course']
        email = request.form['email']
        

        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO students (student_name, course, email)
            VALUES (%s, %s, %s)
        """
        values = (student_name, course, email )

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for('home'))

    return render_template("add.html")


# EDIT STUDENT
@app.route('/edit/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    if request.method == 'POST':
        student_name = request.form['student_name']
        course = request.form['course']
        email = request.form['email']
        
        query = """
            UPDATE students
            SET student_name=%s, course=%s, email=%s, 
            WHERE student_id=%s
        """
        values = (student_name, course, email, student_id)

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for('home'))

    cursor.execute("SELECT * FROM students WHERE student_id=%s", (student_id,))
    student = cursor.fetchone()

    cursor.close()
    connection.close()

    return render_template("edit.html", student=student)


# DELETE STUDENT
@app.route('/delete/<int:student_id>')
def delete_student(student_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM students WHERE student_id=%s", (student_id,))
    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)