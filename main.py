from fastapi    import FastAPI
from uvicorn    import run
from fastapi    import FastAPI

from app.services.db import *
from app.routers import user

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

# Crea las tablas automáticamente
Base.metadata.create_all(bind=engine)

app.include_router(user.router)


if __name__ == "__main__":
    run("main:app", port=8000, reload=True)