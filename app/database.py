import sqlite3
from uuid import uuid4

from .logger import logger

NAME_DB = "catalogo_api.db"


def get_connexion():
    """Abre la conexión con la base de datos devolviendo las filas en forma de diccionario"""
    connexion = sqlite3.connect(NAME_DB)
    connexion.row_factory = sqlite3.Row
    return connexion


def initialize_db():
    """Crea la tabla de items si no existe"""
    conn = get_connexion()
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


def insert_item(name, description, category, price):
    """Inserta un item en la base de datos"""
    try:
        conn = get_connexion()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO items (id, name, description, category, price) VALUES (?, ?, ?, ?, ?)",
            (
                str(uuid4()),  # Crea el uuid para el item
                name,
                description,
                category,
                price,
            ),
        )

        conn.commit()

    except sqlite3.Error as e:
        logger.error(f"Error al insertar item: {e}")
        raise

    finally:
        conn.close()
    return {"message": "Item creado exitosamente"}


def get_all_items():
    """Devuelve todos los items de la tabla de items en la base de datos"""
    try:
        conn = get_connexion()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM items")
        results = cursor.fetchall()

    except sqlite3.Error as e:
        logger.error(f"Error al obtener items: {e}")
        raise

    finally:
        conn.close()

    return results


def get_item_by_id(item_id):
    """Toma un id y devuelve el item correspondiente de la base de datos"""
    try:
        """Devuelve un item de la tabla de items en la base de datos según su id"""
        conn = get_connexion()
        cursor = conn.cursor()
        row = cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()

    except sqlite3.Error as e:
        logger.error(f"Error al obtener item por id: {e}")
        raise

    finally:
        conn.close()

    return row


def update_item_price(item_id, new_price):
    """Edita el precio de un item tomando su id y el nuevo precio"""
    try:
        conn = get_connexion()
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM items WHERE id = ?", (item_id,))
        cursor.execute("UPDATE items SET price = ? WHERE id = ?", (new_price, item_id))
        conn.commit()

    except sqlite3.Error as e:
        logger.error(f"Error al actualizar precio del item: {e}")
        raise

    finally:
        conn.close()

    return {"mensaje": f"El precio del item {item_id} ha sido actualizado"}


def delete_item(item_id):
    """Borra el item con el id introducido permanentemente de la base de datos"""
    conn = get_connexion()
    try:
        conn = get_connexion()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
        conn.commit()

    except sqlite3.Error as e:
        logger.error(f"Error al eliminar item: {e}")
        raise

    finally:
        conn.close()

    # Devolveremos la confirmación triunfante
    return {"mensaje": "El libro ha sido purgado del catálogo de manera irreversible."}
