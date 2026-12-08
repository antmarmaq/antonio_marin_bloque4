from fastapi import FastAPI

from app.database import initialize_db
from app.logic import router as items_router

initialize_db()

app = FastAPI(
    title="API de catálogo de tienda",
    description="API para gestionar un catálogo de objetos de una tienda",
    version="1.0.0",
)

app.include_router(items_router)


@app.get("/")
async def root():
    """Comprueba que la API está funcionando correctamente"""
    return {"message": "Api en funcionamiento."}
