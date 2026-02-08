from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.schemas import *
from ..services.db import *
from ..repository.models import *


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


"""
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
"""
    
@router.get("/", response_model=List[UserResponse])
def obtener_usuarios(db: Session = Depends(get_db)):
    data = db.query(User).all()
    print(data)
    return data

@router.get("/{user_id}", response_model=UserResponse)
def obtener_usuario_id(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user

"""
@router.post("/userjson")
def obtener_usuario_id(user_id: UserId):
    for user in usuarios:
        if user.id == user_id._id: 
            return {"user": user}
    return {"message": "Usuario no encontrado"}
"""

@router.delete("/{user_id}")
def eliminar_usuario_id(user_id: int, db: Session = Depends(get_db)):
    # Busca el usuario en la base de datos
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Elimina el usuario (incluye ventas por CASCADE)
    db.delete(user)
    db.commit()
    
    return {"message": "Usuario eliminado correctamente"}


@router.post("/", response_model=UserResponse)
def crear_usuario(user: UserCreate, db: Session = Depends(get_db)):
    db_user = User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/")
def obtener_usuarios(db: Session = Depends(get_db)):
    return db.query(User).all()


@router.patch("/{user_id}", response_model=UserResponse)
def actualizar_usuario_parcial(user_id: int, user_update: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Actualiza SOLO campos proporcionados
    update_data = user_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    return user