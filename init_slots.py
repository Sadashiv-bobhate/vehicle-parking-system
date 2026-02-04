# init_slots.py

import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "parking.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Add slots safely (avoid duplicates)
for i in range(1, 10):
    slot_number = f"SLOT-{i}"

    cursor.execute(
        "SELECT id FROM slots WHERE slot_number = ?",
        (slot_number,)
    )
    exists = cursor.fetchone()

    if not exists:
        cursor.execute(
            "INSERT INTO slots (slot_number, is_occupied) VALUES (?, 0)",
            (slot_number,)
        )

conn.commit()
conn.close()

print("🚗 Parking slots initialized successfully!")
