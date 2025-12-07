# app/db.py
import sqlite3

DATABASE = 'inventory.db'

def get_db():
    """Conecta y devuelve la conexión a la base de datos."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row # Permite acceder a las columnas por nombre
    return conn

def init_db():
    """Inicializa el esquema de la base de datos y añade datos iniciales."""
    with get_db() as db:
        # Crea la tabla de productos si no existe
        db.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL
            )
        """)
        # Datos de ejemplo
        db.execute("INSERT INTO items (name, quantity) VALUES ('Laptop', 10)")
        db.execute("INSERT INTO items (name, quantity) VALUES ('Monitor', 15)")
        db.execute("INSERT INTO items (name, quantity) VALUES ('Teclado', 50)")
        db.commit()

# Llama a init_db() para asegurar que la DB esté lista al inicio del microservicio.
init_db()