import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="bi12tc12bic",
        database="library_db",
        connect_timeout=10
    )