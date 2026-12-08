from pydantic import BaseModel


class ItemEntrada(BaseModel):
    """Datos que se necesitan para crear o modificar un item"""

    name: str
    description: str
    category: str
    price: float


class ItemUpdate(BaseModel):
    """Datos necesarios para actualizar el precio de un item"""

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
        """Funcion para pasar de fila de diccionario a objeto"""
        return cls(
            row["id"], row["name"], row["description"], row["category"], row["price"]
        )

    def to_dict(self):
        """Función para pasar de objeto a diccionario"""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "category": self.category,
            "price": self.price,
        }
