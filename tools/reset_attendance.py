import sqlite3

conn = sqlite3.connect("database/smartvision.db")

cursor = conn.cursor()

cursor.execute("""
DELETE FROM attendance
WHERE student_id = 1
""")

conn.commit()

print("Attendance Deleted")

conn.close()