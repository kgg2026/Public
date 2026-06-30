import sqlite3

DATABASE = "data/fd_manager.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn
def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Bank Master Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bank_master (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bank_name TEXT NOT NULL UNIQUE
        )
    """)

    # Client Master Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS client_master (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_name TEXT NOT NULL UNIQUE,
            mobile TEXT
        )
    """)

    conn.commit()
    conn.close()

def add_bank(bank_name):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO bank_master (bank_name) VALUES (?)",
            (bank_name,)
        )
        conn.commit()

    except sqlite3.IntegrityError:
        pass

    finally:
        conn.close()
def get_banks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bank_master ORDER BY bank_name")

    banks = cursor.fetchall()

    conn.close()

    return banks


def delete_bank(bank_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM bank_master WHERE id = ?",
        (bank_id,)
    )

    conn.commit()
    conn.close()
def add_client(client_name, mobile):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO client_master (client_name, mobile) VALUES (?, ?)",
            (client_name, mobile)
        )
        conn.commit()

    except sqlite3.IntegrityError:
        pass

    finally:
        conn.close()


def get_clients():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM client_master ORDER BY client_name")

    clients = cursor.fetchall()

    conn.close()

    return clients


def delete_client(client_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM client_master WHERE id = ?",
        (client_id,)
    )

    conn.commit()
    conn.close()    