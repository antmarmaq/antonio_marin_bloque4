import sqlite3
from uuid import uuid4

from app.database import get_connection
from app.logger import logger


def insert_item(name, description, category, price):
    """Inserta un item en la base de datos"""
    new_id = str(uuid4())  # Crea el uuid para el item
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO items (id, name, description, category, price) VALUES (?, ?, ?, ?, ?)",
            (
                new_id,
                name,
                description,
                category,
                price,
            ),
        )

        conn.commit()
        logger.info(f"Item insertado con id: {new_id}")

    except sqlite3.Error as e:
        logger.error(f"Error al insertar item: {e}")
        raise

    finally:
        conn.close()
    return new_id


def get_all_items():
    """Devuelve todos los items de la tabla de items en la base de datos"""
    conn = get_connection()
    try:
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
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,))
        return cursor.fetchone()

    except sqlite3.Error as e:
        logger.error(f"Error al obtener item por id: {e}")
        raise

    finally:
        conn.close()


def update_item_price(item_id, new_price):
    """Edita el precio de un item tomando su id y el nuevo precio"""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE items SET price = ? WHERE id = ?", (new_price, item_id))
        conn.commit()
        logger.info(f"Precio del item {item_id} actualizado a {new_price}")

    except sqlite3.Error as e:
        logger.error(f"Error al actualizar precio del item: {e}")
        raise

    finally:
        conn.close()

    return {"mensaje": f"El precio del item {item_id} ha sido actualizado"}


def delete_item(item_id):
    """Borra el item con el id introducido permanentemente de la base de datos"""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
        conn.commit()
        deleted = cursor.rowcount > 0  # Para devolver True si se eliminó un item
        if deleted:
            logger.info(f"Item {item_id} eliminado de la base de datos")
        return deleted

    except sqlite3.Error as e:
        logger.error(f"Error al eliminar item: {e}")
        raise

    finally:
        conn.close()
