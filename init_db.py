# init_db.py

import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_DIR = os.path.join(BASE_DIR, "database")
os.makedirs(DATABASE_DIR, exist_ok=True)

DB_PATH = os.path.join(DATABASE_DIR, "parking.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS slots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slot_number TEXT NOT NULL,
    is_occupied INTEGER DEFAULT 0
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS vehicles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    number_plate TEXT NOT NULL,
    entry_time DATETIME,
    exit_time DATETIME,
    fee REAL,
    slot_id INTEGER,
    FOREIGN KEY (slot_id) REFERENCES slots(id)
)
''')

conn.commit()
conn.close()

print("✅ Database initialized at:", DB_PATH)
