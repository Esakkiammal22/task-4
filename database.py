import sqlite3

con = sqlite3.connect("students.db", check_same_thread=False)
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students(
    ID INTEGER PRIMARY KEY,
    Name TEXT,
    Department TEXT,
    Age INTEGER
)
""")

con.commit()