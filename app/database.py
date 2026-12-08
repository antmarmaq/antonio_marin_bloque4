import sqlite3

NAME_DB = "catalogo_api.db"


def get_connection():
    """Abre la conexión con la base de datos devolviendo las filas en forma de diccionario"""
    connexion = sqlite3.connect(NAME_DB)
    connexion.row_factory = sqlite3.Row
    return connexion


def initialize_db():
    """Crea la tabla de items si no existe"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()
