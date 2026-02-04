import sqlite3
import os
from datetime import datetime

# Absolute DB path (Render-safe)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "parking.db")

def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def get_free_slot():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM slots WHERE is_occupied = 0 LIMIT 1")
    slot = cursor.fetchone()
    conn.close()

    return slot[0] if slot else None

def occupy_slot(slot_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE slots SET is_occupied = 1 WHERE id = ?",
        (slot_id,)
    )
    conn.commit()
    conn.close()

def add_vehicle(number_plate):
    entry_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    slot_id = get_free_slot()

    if not slot_id:
        print("🚫 No free parking slots!")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(''' 
        INSERT INTO vehicles (number_plate, entry_time, slot_id) 
        VALUES (?, ?, ?)
    ''', (number_plate, entry_time, slot_id))
    conn.commit()
    conn.close()

    occupy_slot(slot_id)

    print(f"✅ Vehicle {number_plate} parked at slot {slot_id} on {entry_time}")
