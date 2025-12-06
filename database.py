import sqlite3

def init_db():
    con = sqlite3.connect("bmi.db")
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            weight REAL,
            height REAL,
            bmi REAL
        )
    """)
    con.commit()

    return con, cur
