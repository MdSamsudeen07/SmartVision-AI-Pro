import sqlite3

conn = sqlite3.connect("database/smartvision.db")

cursor = conn.cursor()

print("\nATTENDANCE TABLE\n")

cursor.execute("""
SELECT *
FROM attendance
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()