import requests
import sqlite3

url = "https://openlibrary.org/search.json?q=python&limit=20"
books = requests.get(url).json()["docs"]

conn = sqlite3.connect("Database/books.db")
cursor = conn.cursor()
cursor.execute("drop table if exists books")
cursor.execute("create table books (title text, author text, year integer)")

for book in books:
    title = book.get("title")
    author = ", ".join(book.get("author_name", []))
    year = book.get("first_publish_year")
    cursor.execute("insert into books values (?, ?, ?)", (title, author, year))

conn.commit()

for row in cursor.execute("select * from books"):
    print(row)

conn.close()