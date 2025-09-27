import sqlite3
DB_NAME = "flights.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT,
            departure TEXT,
            destination TEXT,
            date TEXT,
            seat_number TEXT
        );
    ''')
    conn.commit()
    conn.close()

def insert_reservation(name, flight_number, departure, destination, date, seat_number):
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number) VALUES (?, ?, ?, ?, ?, ?)",
        (name, flight_number, departure, destination, date, seat_number)
    )
    conn.commit()
    conn.close()

def get_all_reservations():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM reservations")
    rows = c.fetchall()
    conn.close()
    return rows

def get_reservation_by_id(res_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM reservations WHERE id = ?", (res_id,))
    row = c.fetchone()
    conn.close()
    return row

def update_reservation(res_id, name, flight_number, departure, destination, date, seat_number):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        UPDATE reservations
        SET name = ?, flight_number = ?, departure = ?, destination = ?, date = ?, seat_number = ?
        WHERE id = ?
    """, (name, flight_number, departure, destination, date, seat_number, res_id))
    conn.commit()
    conn.close()

def delete_reservation(res_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM reservations WHERE id = ?", (res_id,))
    conn.commit()
    conn.close()
