import sqlite3
import os

# Absolute base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database folder + path
DB_PATH = os.path.join(BASE_DIR, "database", "parking.db")

def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS vehicle_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plate TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def insert_plate(plate):
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        'INSERT INTO vehicle_logs (plate) VALUES (?)',
        (plate,)
    )
    conn.commit()
    conn.close()

def get_recent_logs(limit=10):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT plate, timestamp
        FROM vehicle_logs
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_all_slots():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, slot_number, is_occupied FROM slots")
    rows = cursor.fetchall()
    conn.close()

    return [
        {"id": r[0], "slot_number": r[1], "is_occupied": bool(r[2])}
        for r in rows
    ]


def get_all_vehicles():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT number_plate, entry_time, exit_time, fee
        FROM vehicles
        ORDER BY id DESC
    """)
    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "number_plate": r[0],
            "entry_time": r[1],
            "exit_time": r[2],
            "fee": r[3]
        }
        for r in rows
    ]
