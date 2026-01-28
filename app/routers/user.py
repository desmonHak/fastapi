from fastapi import APIRouter

from app.schemas import User


usuarios = []


"""
APIRouter: es FastAPI, APIRouter es una clase que se utiliza para 
organizar y estructurar rutas de API.

prefix="/user": Este enrutador se configura con un prefijo de ruta "/user". 
Esto significa que todas las rutas definidas dentro de este enrutador estarán
precedidas por "/user". Por ejemplo, si existe una ruta llamada 
"/crear_usuario", la ruta completa sería "/user/crear_usuario".

prefix="/user": Este enrutador se configura con un prefijo de ruta "/user". 
Esto significa que todas las rutas definidas dentro de este enrutador 
estarán precedidas por "/user". Por ejemplo, si existe una ruta llamada
"/crear_usuario", la ruta completa sería "/user/crear_usuario".

A continuación, hay que cambiar la palabra app en todas las rutas del 
fichero user.py y poner router.
"""
router = APIRouter(
    prefix="/user",
    tags=["Users"]
)

@router.get("/ruta1")
def ruta1():
    return {
        "message": "¡Hola desde la ruta 1!"
    }

@router.post("/user")
def crear_usuario(user: User):
    print(user.model_dump())
    usuarios.append(user)
    return {
        "message": "¡Hola desde la ruta 2 usuario " + user.__str__() + "!"
    }
    
@router.get("/user")
def obtener_usuarios():
    return usuarios

@router.post("/user/{user_id}")
def obtener_usuario_id(user_id: int):
    for user in usuarios:
        # se podria usar user["id"] en lugar de user.id en teoria
        if user.id == user_id: 
            return {"user": user}
    return {"message": "Usuario no encontrado"}
