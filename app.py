from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# create DB
def init_db():
    conn = sqlite3.connect('messages.db')
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, text TEXT)')
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    conn = sqlite3.connect('messages.db')
    c = conn.cursor()
    c.execute("SELECT * FROM messages")
    data = c.fetchall()
    conn.close()
    return render_template("index.html", messages=data)

@app.route("/add", methods=["POST"])
def add():
    text = request.form["message"]
    conn = sqlite3.connect('messages.db')
    c = conn.cursor()
    c.execute("INSERT INTO messages (text) VALUES (?)", (text,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run()