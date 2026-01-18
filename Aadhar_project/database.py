# database.py
import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = 'aadhar_data.db'

def init_db():
    """Creates the table only when if it doesn't exist."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS aadhar_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aadhar_number TEXT,
            status TEXT,
            reason TEXT,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_record(number, status, reason):
    """Inserts a new verification record."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute('''
        INSERT INTO aadhar_records (aadhar_number, status, reason, timestamp) 
        VALUES (?, ?, ?, ?)
    ''', (number, status, reason, current_time))
    conn.commit()
    conn.close()

def fetch_all_records():
    """Returns all records as a Pandas DataFrame."""
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM aadhar_records ORDER BY id DESC", conn)
    conn.close()
    return df

