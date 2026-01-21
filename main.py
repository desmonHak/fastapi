from fastapi    import FastAPI
from uvicorn    import run

from pydantic   import BaseModel
from typing     import Optional
from datetime   import datetime

class User(BaseModel):
    id:             int = None
    nombre:         str
    apellido:       str
    direccion:      str
    telefono:       int
    creacion_user:  datetime = datetime.now()

    def __str__(self):
        return "id: {0}, nombre: {1}, apellido: {2}, direccion: {3}, telefono: {4}, creacion_user: {5}".format(
            self.id,
            self.nombre,
            self.apellido,
            self.direccion,
            self.telefono,
            self.creacion_user
        )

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
def ruta2(user: User):
    print(user)
    return {
        "message": "¡Hola desde la ruta 2 usuario " + user.__str__() + "!"
    }

if __name__ == "__main__":
    run("main:app", port=8000, reload=True)