# app/db.py (COMPLETO Y CORREGIDO)
import sqlite3
from flask import g # <--- NECESARIO para close_db

DATABASE = 'inventory.db'

# --- Función Corregida para Gunicorn/SQLite ---
def get_db():
    """Conecta y devuelve la conexión a la base de datos."""
    if 'db' not in g:
        g.db = sqlite3.connect(
            DATABASE,
            detect_types=sqlite3.PARSE_DECLTYPES,
            check_same_thread=False # <--- CLAVE
        )
        g.db.row_factory = sqlite3.Row
    return g.db

# --- FUNCIÓN QUE FALTABA O FUE BORRADA ---
def close_db(e=None): 
    """Cierra la conexión a la base de datos al finalizar la solicitud."""
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db():
    """Inicializa el esquema de la base de datos y añade datos iniciales."""
    # Para la inicialización, usamos una conexión directa
    conn = sqlite3.connect(DATABASE)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL
        )
    """)
    try:
        conn.execute("INSERT INTO items (name, quantity) VALUES ('Laptop', 10)")
        conn.execute("INSERT INTO items (name, quantity) VALUES ('Monitor', 15)")
        conn.execute("INSERT INTO items (name, quantity) VALUES ('Teclado', 50)")
        conn.commit()
    except sqlite3.IntegrityError:
        pass
    conn.close()