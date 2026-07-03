import sqlite3

conn = sqlite3.connect(
    "database/smartvision.db"
)

cursor = conn.cursor()

cursor.execute("""

INSERT OR IGNORE INTO admins
(username, password)

VALUES

('admin', 'admin123')

""")

conn.commit()

conn.close()

print("Admin Created Successfully")