from uuid import uuid4

from fastapi import APIRouter

from app.database import *
from app.modelos import *

router = APIRouter(prefix="/items", tags=["Items"])


@router.post("/")
async def create_item(item: ItemEntrada):
    new_id = str(uuid4())
    return insert_item(new_id, item.name, item.description, item.category, item.price)


@router.get("/")
def listar_items():
    return get_all_items()


@router.get("/{item_id}")
def obtener_item_por_id(item_id: str):
    item = get_item_by_id(item_id)
    return item


@router.put("/{item_id}")
def actualizar_precio_item(item_id: str, datos: ItemUpdate):
    return update_item_price(item_id, datos.price)


@router.delete("/{item_id}")
def eliminar_item(item_id: str):
    return delete_item(item_id)
