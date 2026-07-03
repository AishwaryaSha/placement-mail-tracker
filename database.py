import sqlite3
import os

DB_PATH = "data/tracker.db"

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs(

id INTEGER PRIMARY KEY AUTOINCREMENT,

company TEXT,

category TEXT,

title TEXT,

deadline TEXT,

oa_date TEXT,

status TEXT,

summary TEXT,

email_count INTEGER,

thread_id TEXT,

last_updated TEXT

)
""")

conn.commit()

conn.close()