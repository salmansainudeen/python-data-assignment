# Q1 - get books from the Open Library API, save them in SQLite, print them

import requests
import sqlite3

# step 1: call the API
url = "https://openlibrary.org/search.json?q=python"
response = requests.get(url, timeout=10)
response.raise_for_status()  # stop with a clear error if the request failed
print("Status code:", response.status_code)

data = response.json()

# step 2: look at one result to see which fields we need
print(data["docs"][0])
# title -> "title", author -> "author_name" (a list), year -> "first_publish_year"

# step 3: build a list of (title, author, year) from the first 10 results
books = []
for doc in data["docs"][:10]:
    title = doc.get("title")
    author = doc.get("author_name", ["Unknown"])[0]
    year = doc.get("first_publish_year")
    books.append((title, author, year))

# step 4: create the database and table, then insert the books
# (title + author is UNIQUE and OR IGNORE skips books already saved)
conn = sqlite3.connect("books.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        year INTEGER,
        UNIQUE(title, author)
    )
""")

cur.executemany("INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)", books)
conn.commit()

# step 5: read everything back and print it
cur.execute("SELECT * FROM books")
for row in cur.fetchall():
    print(row)

conn.close()
