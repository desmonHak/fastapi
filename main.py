from fastapi import FastAPI
from uvicorn import run

"""
Para ejecutar FastAPI: FastAPI proporciona un 
servidor local para probar la API antes de pasar a producción. 
Se llama: uvicorn; ejecutar este comando: 
    uvicorn main:app
- uvicorn es el servidor 
- main es el nombre del fichero raiz que queremos arrancar
- :app es la instancia de FastAPI
"""
app = FastAPI()


@app.get("/ruta1")
def ruta1():
    return {
        "message": "¡Hola desde la ruta 1!"
    }

@app.post("/ruta2")
def ruta2(user):
    print(user)
    return {
        "message": "¡Hola desde la ruta 2 usuario " + user + "!"
    }

if __name__ == "__main__":
    run("main:app", port=8000, reload=True)