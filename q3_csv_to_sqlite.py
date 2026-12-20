# Q3 - read users from a CSV file and insert them into SQLite

import csv
import sqlite3

users = []
with open("data/users.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # no @ means the email is wrong
        if "@" not in row["email"]:
            print("Skipping bad email:", row["email"])
            continue
        users.append((row["name"], row["email"]))

conn = sqlite3.connect("users.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE
    )
""")

# email is UNIQUE, so OR IGNORE skips users already added
cur.executemany("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", users)
conn.commit()

cur.execute("SELECT * FROM users")
for row in cur.fetchall():
    print(row)

conn.close()
