from uuid import uuid4

from pydantic import BaseModel


class ItemEntrada(BaseModel):
    """Datos que se necesitan para crear o modificar un item"""

    name: str
    description: str
    category: str
    price: float

class ItemUpdate(BaseModel):
    price: float

class Item:
    """Los items que tendremos en la base de datos"""

    def __init__(
        self, id: str, name: str, description: str, category: str, price: float
    ):
        self.id = id
        self.name = name
        self.description = description
        self.category = category
        self.price = price

    @classmethod
    def from_row(cls, row):
        """Funcion para pasar de fila de la base de datos a objeto"""
        return cls(
            row["id"], row["name"], row["description"], row["category"], row["price"]
        )

    def to_dict(self):
        """Función para pasar de objeto a fila de la base de datos"""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "category": self.category,
            "price": self.price,
        }
