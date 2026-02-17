from flask import Flask, render_template, request, redirect, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# Create database
def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            skill TEXT
        )
    ''')
    conn.close()

# API route for React
@app.route('/api/candidates')
def api_candidates():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM candidates")
    rows = cursor.fetchall()

    conn.close()

    candidates = []

    for row in rows:
        candidates.append({
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "skill": row[3]
        })

    return jsonify(candidates)

# Add candidate
@app.route('/add', methods=['POST'])
def add():

    name = request.form['name']
    email = request.form['email']
    skill = request.form['skill']

    conn = sqlite3.connect('database.db')
    conn.execute(
        "INSERT INTO candidates (name, email, skill) VALUES (?, ?, ?)",
        (name, email, skill)
    )

    conn.commit()
    conn.close()

    return "Added"

# Delete candidate
@app.route('/delete/<int:id>')
def delete(id):

    conn = sqlite3.connect('database.db')
    conn.execute("DELETE FROM candidates WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return "Deleted"

# Run app
if __name__ == '__main__':
    init_db()
    app.run(debug=True)
