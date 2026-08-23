from flask import Flask, request, jsonify, send_from_directory
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

load_dotenv()  # reads .env file automatically

app = Flask(__name__)

DB_CONFIG = {
    'host':     os.getenv('DB_HOST', 'localhost'),
    'port':     int(os.getenv('DB_PORT', 3306)),
    'user':     os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'Hare@krishna12'),
    'database': os.getenv('DB_NAME', 'task_manager_db')
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)


@app.route('/')
def index():
    return send_from_directory('.', 'index.html')


@app.route('/tasks', methods=['GET'])
def get_tasks():
    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM tasks ORDER BY id ASC")
        tasks = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(tasks)
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    name = (data.get('name') or '').strip()
    description = (data.get('description') or '').strip()
    if not name:
        return jsonify({'error': 'Task name is required'}), 400
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (name, description) VALUES (%s, %s)", (name, description))
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return jsonify({'id': new_id, 'name': name, 'description': description, 'completed': 0}), 201
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.json
    try:
        conn = get_db()
        cursor = conn.cursor()
        if 'completed' in data:
            cursor.execute("UPDATE tasks SET completed=%s WHERE id=%s", (int(data['completed']), task_id))
        else:
            name = (data.get('name') or '').strip()
            description = (data.get('description') or '').strip()
            if not name:
                return jsonify({'error': 'Task name is required'}), 400
            cursor.execute("UPDATE tasks SET name=%s, description=%s WHERE id=%s", (name, description, task_id))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'success': True})
    except Error as e:
        return jsonify({'error': str(e)}), 500


@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id=%s", (task_id,))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'success': True})
    except Error as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("Connecting to MySQL using settings from .env ...")
    try:
        test = get_db()
        test.close()
        print("MySQL connection successful!")
    except Error as e:
        print(f"ERROR: Could not connect to MySQL -> {e}")
        exit(1)
    app.run(debug=True, port=5000)