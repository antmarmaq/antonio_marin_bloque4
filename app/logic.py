from fastapi import APIRouter, HTTPException

from app import database
from app.modelos import Item, ItemEntrada, ItemUpdate

router = APIRouter(prefix="/items", tags=["Items"])


@router.post("", status_code=201)
async def create_item(item: ItemEntrada):
    """Toma un item y lo inserta en la base de datos"""
    new_id = database.insert_item(
        item.name, item.description, item.category, item.price
    )
    return Item(
        new_id, item.name, item.description, item.category, item.price
    ).to_dict()


@router.get("")
def listar_items():
    """Devuelve todos los items de la tabla de items en la base de datos"""
    return [Item.from_row(item).to_dict() for item in database.get_all_items()]


@router.get("/{item_id}")
def get_item_from_id(item_id: str):
    """Toma un id y devuelve el item correspondiente de la base de datos"""
    item = database.get_item_by_id(item_id)
    # Lanzamos un error HTTP 404 si no se encuentra el item
    if item is None:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return Item.from_row(item).to_dict()


@router.put("/{item_id}")
def actualizar_precio_item(item_id: str, datos: ItemUpdate):
    """Toma un id y un precio y actualiza el precio del item con el id correspondiente"""
    item = database.get_item_by_id(item_id)
    # Lanzamos un error HTTP 404 si no se encuentra el item
    if item is None:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return database.update_item_price(item_id, datos.price)


@router.delete("/{item_id}")
def eliminar_item(item_id: str):
    """Toma un id y elimina el item al que le corresponda si lo encuentra"""
    if not database.delete_item(item_id):
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return {"message": "Elemento eliminado correctamente"}
