import sqlite3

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
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()
