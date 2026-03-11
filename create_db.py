import sqlite3

conn = sqlite3.connect("jobs.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE applications (
id INTEGER PRIMARY KEY AUTOINCREMENT,
company TEXT,
role TEXT,
date_applied TEXT,
status TEXT,
notes TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully")