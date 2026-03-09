import sqlite3

conn = sqlite3.connect("logins.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE logins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount TEXT,
    password TEXT
)
""")

conn.commit()
conn.close()

print("Database and table created successfully")