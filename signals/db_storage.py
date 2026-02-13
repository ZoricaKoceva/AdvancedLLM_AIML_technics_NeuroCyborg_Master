import sqlite3
from datetime import datetime

def store_text(text):
    conn = sqlite3.connect("neuro_data.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS neuro_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            content TEXT_
        )
    """)

    c.execute(
        "INSERT INTO neuro_logs (timestamp, content) VALUES (?, ?)",
        (datetime.utcnow().isoformat(), text)
    )

    conn.commit()
    conn.close()
