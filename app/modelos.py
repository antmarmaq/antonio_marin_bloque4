from pydantic import BaseModel


class LibroEntrada(BaseModel):
    titulo: str
    autor: str
    anio: int


class LibroActualizacion(BaseModel):
    anio: int
