import csv
import sqlite3

db = sqlite3.connect("users.db")
db.execute("CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT)")

file = open("users.csv")
reader = csv.DictReader(file)

for row in reader:
    name = row["name"]
    email = row["email"]
    db.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))

db.commit()

for row in db.execute("SELECT * FROM users"):
    print(row)

file.close()
db.close()
