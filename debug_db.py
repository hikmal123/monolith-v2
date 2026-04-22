import sqlite3
import json

try:
    conn = sqlite3.connect('carsweb.db')
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [t[0] for t in cursor.fetchall()]
    print("Tables:", tables)
    for t in tables:
        cursor.execute(f"PRAGMA table_info({t});")
        cols = cursor.fetchall()
        print(f"Schema for {t}:", cols)
        
        # also print rows if any
        if t != 'sqlite_sequence':
            cursor.execute(f"SELECT * FROM {t} LIMIT 5;")
            rows = cursor.fetchall()
            print(f"Data in {t}:", rows)
            
except Exception as e:
    print("DB Error:", e)
