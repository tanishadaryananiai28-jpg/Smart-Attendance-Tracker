from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# CREATE DATABASE
def init_db():
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS attendance(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            subject TEXT,
            status TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# HOME PAGE
@app.route('/')
def home():
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()

    c.execute("SELECT * FROM attendance")
    data = c.fetchall()

    conn.close()

    return render_template('index.html', data=data)

# ADD ATTENDANCE
@app.route('/add', methods=['POST'])
def add():

    name = request.form['name']
    subject = request.form['subject']
    status = request.form['status']

    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()

    c.execute("INSERT INTO attendance(name, subject, status) VALUES(?,?,?)",
              (name, subject, status))

    conn.commit()
    conn.close()

    return redirect('/')

# DELETE ATTENDANCE
@app.route('/delete/<int:id>')
def delete(id):

    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()

    c.execute("DELETE FROM attendance WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)