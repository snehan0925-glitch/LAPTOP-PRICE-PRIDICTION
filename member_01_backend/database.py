"""SQLite catalogue initialised from the supplied CSV dataset."""
from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "database" / "laptops.db"
CSV_PATH = ROOT / "laptops_data.csv"

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialise_database():
    frame = pd.read_csv(CSV_PATH)
    with get_connection() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS laptops (
            id INTEGER PRIMARY KEY, name TEXT NOT NULL, brand TEXT NOT NULL,
            price REAL NOT NULL, color TEXT, screen_size REAL, storage TEXT,
            ram TEXT, processor TEXT)""")
        count = conn.execute("SELECT COUNT(*) FROM laptops").fetchone()[0]
        if count == 0:
            for _, r in frame.iterrows():
                conn.execute("""INSERT INTO laptops
                (id,name,brand,price,color,screen_size,storage,ram,processor)
                VALUES (?,?,?,?,?,?,?,?,?)""", (
                    int(r["id"]), str(r["name"]), str(r["brand"]), float(r["price"]),
                    str(r["color"]), float(r["size"]), str(r["storage"]),
                    str(r["ram"]), str(r["processor"])))
        conn.commit()

def list_laptops():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM laptops ORDER BY price ASC").fetchall()
    return [dict(row) for row in rows]

def recommend_laptops(budget, brand=None, min_ram_gb=None, storage=None):
    query = "SELECT * FROM laptops WHERE price <= ?"
    params = [budget]
    if brand:
        query += " AND lower(brand) = lower(?)"; params.append(brand)
    if min_ram_gb:
        query += " AND CAST(REPLACE(lower(ram),'gb','') AS INTEGER) >= ?"; params.append(min_ram_gb)
    if storage:
        query += " AND lower(storage) = lower(?)"; params.append(storage)
    query += " ORDER BY price ASC LIMIT 20"
    with get_connection() as conn:
        rows = conn.execute(query, params).fetchall()
    return [dict(row) for row in rows]
