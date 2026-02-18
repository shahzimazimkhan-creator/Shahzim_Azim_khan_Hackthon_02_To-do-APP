from flask import Flask, render_template, request, redirect
import sqlite3
app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('todos.db')
    conn.execute('CREATE TABLE IF NOT EXISTS todos (id INTEGER PRIMARY KEY, task TEXT, done BOOLEAN)')
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('todos.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM todos")
    todos = cursor.fetchall()
    conn.close()
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add():
    task = request.form['task']
    conn = sqlite3.connect('todos.db')
    conn.execute("INSERT INTO todos (task, done) VALUES (?, ?)", (task, False))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/done/<int:todo_id>')
def done(todo_id):
    conn = sqlite3.connect('todos.db')
    conn.execute("UPDATE todos SET done = 1 WHERE id = ?", (todo_id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/delete/<int:todo_id>')
def delete(todo_id):
    conn = sqlite3.connect('todos.db')
    conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
