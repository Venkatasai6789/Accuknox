import requests
import sqlite3

try:
    response = requests.get("https://openlibrary.org/search.json?q=python&limit=5")
    data = response.json()
    books = data["docs"]
except Exception:
    print("Could not get books from the API.")
    books = []

db = sqlite3.connect("books.db")
db.execute("CREATE TABLE IF NOT EXISTS books (title TEXT, author TEXT, year INTEGER)")

for book in books:
    title = book.get("title", "Unknown")
    authors = book.get("author_name")
    if authors:
        author = authors[0]
    else:
        author = "Unknown"
    year = book.get("first_publish_year")
    db.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))

db.commit()

for book in db.execute("SELECT title, author, year FROM books"):
    title = book[0]
    author = book[1]
    year = book[2]
    print(title, "-", author, "-", year)

db.close()
