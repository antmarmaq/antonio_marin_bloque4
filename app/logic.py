from uuid import uuid4

from fastapi import APIRouter, HTTPException, Request

from app.database import get_connexion
from app.modelos import *

router = APIRouter(prefix="/items", tags=["Items"])


@router.post("/")
async def create_item(item: ItemEntrada):
    """Crea un nuevo item y lo introduce en la base de datos, devuelve un mensaje de éxito"""
    conn = get_connexion()

    try:
        with conn.cursor() as c:
            c.execute(
                "INSERT INTO items (id, name, description, category, price) VALUES (?, ?, ?, ?, ?)",
                (
                    str(uuid4()),
                    item.name,
                    item.description,
                    item.category,
                    item.price,
                ),
            )
        conn.commit()
    finally:
        conn.close()
    return {"message": "Item creado exitosamente"}

@router.get("/")
def listar_items():
    """Devuelve una lista de todos los items registrados en la base de datos"""
    conn = get_connexion()
    try:
        with conn.cursor() as c:
            c.execute("SELECT * FROM items")
            resultados = c.fetchall()
    finally:
        conn.close()

    return resultados

@router.put("/{item_id}")
def actualizar_precio_item(item_id: str, datos: ItemUpdate):
    conn = get_connexion()
    try:
        with conn.cursor() as c:
            c.execute("SELECT 1 FROM items WHERE id = %s", (item_id,))
            if c.fetchone() is None:
                conn.close()
                raise HTTPException(status_code=404, detail="El item solicitado no existe.")

            c.execute("UPDATE items SET price = %s WHERE id = %s", (datos.price, item_id))
        conn.commit()
    finally:
        conn.close()

    return {"mensaje": f"El precio del item {item_id} ha sido actualizado"}