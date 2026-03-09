import sqlite3

conn = sqlite3.connect("logins.db")

conn.execute("""

CREATE TABLE logins(
id INTEGER PRIMARY KEY AUTOINCREMENT,
amount TEXT,
password TEXT
)

""")

conn.close()