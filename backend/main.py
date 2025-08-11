from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import sqlite3
import os

app = FastAPI()

DB_PATH = os.getenv("DB_PATH", "sqlite.db")
os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)  # Ensure dir exists

@app.get("/")
def read_root():
    return {"message": "Welcome to FastShop API!"}

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.on_event("startup")
def startup():
    if not os.path.exists(DB_PATH):
        conn = get_db_connection()
        try:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL
                )
            """)
            conn.commit()
        finally:
            conn.close()

class Item(BaseModel):
    id: int | None = None
    name: str

@app.get("/items", response_model=List[Item])
def read_items():
    conn = get_db_connection()
    try:
        rows = conn.execute("SELECT id, name FROM items").fetchall()
        return [Item(id=row["id"], name=row["name"]) for row in rows]
    finally:
        conn.close()

@app.post("/items", response_model=Item)
def create_item(item: Item):
    conn = get_db_connection()
    try:
        cursor = conn.execute("INSERT INTO items (name) VALUES (?)", (item.name,))
        conn.commit()
        item.id = cursor.lastrowid
        return item
    finally:
        conn.close()
