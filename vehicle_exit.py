import sqlite3
import os
from datetime import datetime

# Absolute DB path (Render-safe)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "parking.db")

def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def calculate_fee(entry_time_str):
    entry_time = datetime.strptime(entry_time_str, "%Y-%m-%d %H:%M:%S")
    now = datetime.now()
    duration = (now - entry_time).total_seconds() / 3600  # hours
    rate_per_hour = 10  # ₹10 per hour
    return round(duration * rate_per_hour, 2)

def release_slot(slot_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE slots SET is_occupied = 0 WHERE id = ?",
        (slot_id,)
    )
    conn.commit()
    conn.close()

def process_exit(number_plate):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT id, entry_time, slot_id
        FROM vehicles
        WHERE number_plate = ? AND exit_time IS NULL
        ORDER BY id DESC
        LIMIT 1
    ''', (number_plate,))
    result = cursor.fetchone()

    if not result:
        print("🚫 Vehicle not found or already exited.")
        conn.close()
        return

    vehicle_id, entry_time, slot_id = result
    fee = calculate_fee(entry_time)
    exit_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute('''
        UPDATE vehicles
        SET exit_time = ?, fee = ?
        WHERE id = ?
    ''', (exit_time, fee, vehicle_id))

    conn.commit()
    conn.close()

    release_slot(slot_id)

    print(f"✅ Vehicle {number_plate} exited at {exit_time}")
    print(f"🕓 Duration: {entry_time} → {exit_time}")
    print(f"💸 Fee: ₹{fee}")
    print(f"📦 Slot {slot_id} is now free")
