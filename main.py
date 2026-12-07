from fastapi import FastAPI

app = FastAPI(title="Catálogo API")


@app.get("/")
def root():
    return {"Hola mundo"}
