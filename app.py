import os

import psycopg
from flask import Flask, redirect, render_template, request, url_for
from psycopg.rows import dict_row

app = Flask(__name__)


def get_connection():
    return psycopg.connect(os.environ['DATABASE_URL'], row_factory=dict_row)


def initialize_database():
    with get_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                status VARCHAR(20) NOT NULL DEFAULT 'Pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')


@app.get('/')
def index():
    with get_connection() as conn:
        tasks = conn.execute('SELECT id, title, status FROM tasks ORDER BY id DESC').fetchall()
    return render_template('index.html', tasks=tasks)


@app.post('/add')
def add_task():
    title = request.form.get('title', '').strip()
    if 0 < len(title) <= 255:
        with get_connection() as conn:
            conn.execute('INSERT INTO tasks (title) VALUES (%s)', (title,))
    return redirect(url_for('index'))


@app.post('/complete/<int:task_id>')
def complete_task(task_id):
    with get_connection() as conn:
        conn.execute('UPDATE tasks SET status = %s WHERE id = %s', ('Completed', task_id))
    return redirect(url_for('index'))


@app.post('/delete/<int:task_id>')
def delete_task(task_id):
    with get_connection() as conn:
        conn.execute('DELETE FROM tasks WHERE id = %s', (task_id,))
    return redirect(url_for('index'))


initialize_database()
