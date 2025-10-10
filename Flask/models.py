import sqlite3

conn = sqlite3.connect("http://127.0.0.1:5000/")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Orders (
    id INTEGER PRIMARY KEY,
    car_id INTEGER,
    name TEXT,
    surname TEXT,
    email TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (car_id) REFERENCES Stokman(id)
)
""")

conn.commit()
conn.close()
