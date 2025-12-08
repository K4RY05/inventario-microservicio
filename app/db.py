# app/db.py
import sqlite3
from flask import g

DATABASE = 'inventory.db'


# ---------------------------
# Obtener conexión por request
# ---------------------------
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(
            DATABASE,
            detect_types=sqlite3.PARSE_DECLTYPES,
            check_same_thread=False
        )
        g.db.row_factory = sqlite3.Row
    return g.db


# ---------------------------
# Cerrar la DB al terminar
# ---------------------------
def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()


# ---------------------------
# Inicializar Base de Datos
# ---------------------------
def init_db():
    """Crea la tabla completa con price y category. 
       Si ya existe, agrega las columnas faltantes.
    """
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()

    # Crear tabla si no existe
    cur.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL DEFAULT 0,
            category TEXT DEFAULT 'General'
        )
    """)

    # --- Agregar columnas si faltan ---
    def add_column(name, type_def, default):
        try:
            cur.execute(f"ALTER TABLE items ADD COLUMN {name} {type_def} DEFAULT {default}")
        except sqlite3.OperationalError:
            pass  # Ya existe

    add_column("price", "REAL", 0)
    add_column("category", "TEXT", "'General'")

    # Revisar si tiene datos
    cur.execute("SELECT COUNT(*) FROM items")
    count = cur.fetchone()[0]

    if count == 0:
        cur.execute("INSERT INTO items (name, quantity, price, category) VALUES ('Laptop', 10, 899.99, 'Electrónica')")
        cur.execute("INSERT INTO items (name, quantity, price, category) VALUES ('Monitor', 15, 250.00, 'Electrónica')")
        cur.execute("INSERT INTO items (name, quantity, price, category) VALUES ('Teclado', 50, 19.99, 'Accesorios')")
        conn.commit()

    conn.close()
