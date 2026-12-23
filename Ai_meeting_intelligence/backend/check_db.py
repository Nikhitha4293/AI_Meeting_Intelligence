import sqlite3
from database import DATABASE_NAME

print("Database:", DATABASE_NAME)

conn = sqlite3.connect(DATABASE_NAME)

cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

print(cursor.fetchall())

conn.close()