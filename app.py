from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"estado": "activo", "mensaje": "Desplegado con Docker y GitHub Actions"}

@app.get("/suma/{a}/{b}")
def sumar(a: int, b: int):
    return {"resultado": a + b}
