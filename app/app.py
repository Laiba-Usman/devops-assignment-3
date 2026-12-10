from flask import Flask, request, redirect, render_template_string
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "db"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "root123"),
        database=os.getenv("DB_NAME", "bookdb")
    )

@app.route("/")
def home():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM books ORDER BY id DESC")
        books = cursor.fetchall()
        cursor.close()
        conn.close()

        return render_template_string("""
        <h1>Book Management System</h1>

        <h2>Add New Book</h2>
        <form action="/add" method="POST">
            <input name="title" placeholder="Book Title" required>
            <input name="author" placeholder="Author" required>
            <button type="submit">Add Book</button>
        </form>

        <h2>Book List</h2>
        <ul>
        {% for book in books %}
            <li>{{ book.title }} - {{ book.author }}</li>
        {% endfor %}
        </ul>
        """, books=books)

    except Exception as e:
        return f"Database Error: {e}", 500

@app.route("/add", methods=["POST"])
def add_book():
    title = request.form.get("title")
    author = request.form.get("author")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (title, author) VALUES (%s, %s)",
        (title, author)
    )
    conn.commit()
    cursor.close()
    conn.close()

    return redirect("/")

@app.route("/health")
def health():
    return "Application is healthy!", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
