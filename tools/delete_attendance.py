import sqlite3

conn = sqlite3.connect("database/smartvision.db")

cursor = conn.cursor()

cursor.execute("DELETE FROM attendance")

conn.commit()

print("Attendance Cleared")

conn.close()