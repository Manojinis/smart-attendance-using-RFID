# init_db.py
import sqlite3

conn = sqlite3.connect('attendance.db')
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS attendance (tag_id TEXT, timestamp TEXT)')
conn.commit()
conn.close()

print("✅ attendance.db created successfully")
