import sqlite3

conn = sqlite3.connect("mutual_fund.db")
print("Database connected successfully!")

conn.close()