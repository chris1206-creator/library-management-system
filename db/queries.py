"""Module for database queries in the library management system."""
from db.connection import get_connection

def add_book(title, author, quantity):
    db = get_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, quantity) VALUES (%s, %s, %s)",
        (title, author, quantity)
    )
    db.commit()
    cursor.close()
    db.close()

def view_books():
    db = get_connection()
    cursor = db.cursor()
    cursor.execute("SELECT id, title, author, quantity FROM books")
    rows = cursor.fetchall()
    cursor.close()
    db.close()
    return rows

def register_student(name, roll_no):
    db = get_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO students (name, roll_no) VALUES (%s, %s)",
        (name, roll_no)
    )
    db.commit()
    cursor.close()
    db.close()

def issue_book(student_id, book_id):
    db = get_connection()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE books SET quantity = quantity - 1 WHERE id = %s and quantity > 0",
        (book_id,)
    )
    if cursor.rowcount:
        cursor.execute(
            "INSERT INTO issues (student_id, book_id) VALUES (%s, %s)",
            (student_id, book_id)
        )
        db.commit()
        return True
    return False

def return_book(issue_id):
    db = get_connection()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE books AS b INNER JOIN issues AS i USING (id) "
        "SET b.quantity = b.quantity + 1 WHERE i.id = %s",
        (issue_id,)
    )
    if cursor.rowcount:
        cursor.execute("DELETE FROM issues WHERE id = %s", (issue_id,))
        db.commit()
    cursor.close()
    db.close()
