# rfid_reader.py
import serial
import sqlite3
from datetime import datetime

def log_attendance(tag_id):
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()
    c.execute('INSERT INTO attendance (tag_id, timestamp) VALUES (?, ?)', (tag_id, datetime.now()))
    conn.commit()
    conn.close()
    print(f"[✓] Attendance marked for {tag_id}")

def listen_serial(port='COM3', baudrate=9600):
    ser = serial.Serial(port, baudrate)
    print("Listening for RFID tags...")
    while True:
        tag = ser.readline().decode().strip()
        if tag:
            log_attendance(tag)

if __name__ == "__main__":
    listen_serial()
