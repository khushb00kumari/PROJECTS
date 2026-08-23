from flask import Flask
from flask import render_template
from flask import request
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Hare@krishna12",
        database="flaskcrud"
    )
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    connection.close()
    return render_template("home.html", students=students)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        course = request.form['course']
        city = request.form['city']

        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Hare@krishna12",
            database="flaskcrud"
        )
        cursor = connection.cursor()
        query = """
        INSERT INTO students(name,course,city)
        VALUES(%s,%s,%s)
        """
        values = (name, course, city)
        cursor.execute(query, values)
        connection.commit()
        connection.close()

    return render_template("add.html")

@app.route('/edit/<id>', methods=['GET', 'POST'])
def edit(id):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Hare@krishna12",
        database="flaskcrud"
    )
    cursor = connection.cursor()

    if request.method == 'POST':
        name = request.form['name']
        course = request.form['course']
        city = request.form['city']
        query = """
        UPDATE students
        SET name=%s, course=%s, city=%s
        WHERE id=%s
        """
        values = (name, course, city, id)
        cursor.execute(query, values)
        connection.commit()

    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()
    connection.close()
    return render_template("edit.html", student=student)

@app.route('/delete/<id>')
def delete(id):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Hare@krishna12",
        database="flaskcrud"
    )
    cursor = connection.cursor()
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    connection.commit()
    connection.close()
    return "Deleted Successfully"

app.run(debug=True)