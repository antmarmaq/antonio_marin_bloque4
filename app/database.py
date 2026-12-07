import sqlite3
from uuid import uuid4

NAME_DB = "catalogo_api.db"


def get_connexion():
    """Abre la conexión con la base de datos devolviendo las filas en forma de diccionario"""
    conexion = sqlite3.connect(NAME_DB)
    conexion.row_factory = sqlite3.Row
    return conexion


def initialize_db():
    """Crea la tabla de items si no existe"""
    conn = get_connexion()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)

    def insert_item(name, description, category, price):
        """Inserta un item en la base de datos"""
        conn = get_connexion()
        conn.execute(
            "INSERT INTO items (id, name, description, category, price) VALUES (?, ?, ?, ?, ?)",
            (
                str(uuid4()),
                name,
                description,
                category,
                price,
            ),  # nos crea un nuevo uuid que insertamos directamente cuando se crea un nuevo item
        )

    conn.commit()
    conn.close()
