from sqlalchemy     import  Column, Integer, String,  \
                            Float, Boolean, DateTime, \
                            ForeignKey
from sqlalchemy.orm import relationship

from pydantic       import BaseModel
from typing         import Optional
from datetime       import datetime

class VentaResponse(BaseModel):
    id: int
    venta: int
    ventas_productos: int
    username: str  # Incluye datos del usuario
    
    class Config:
        from_attributes = True
    
class UserId(BaseModel):
    _id: int
    
class UserUpdate(BaseModel):
    username: Optional[str] = None
    apellido: Optional[str] = None
    direccion: Optional[str] = None
    telefono: Optional[int] = None
    correo: Optional[str] = None
    estado: Optional[bool] = None
    # NO incluye password ni id (no se actualizan)
    
    class Config:
        from_attributes = True
    
class UserBase(BaseModel):
    username: str
    password: str
    apellido: Optional[str] = None
    direccion: Optional[str] = None
    telefono: Optional[int] = None
    correo: Optional[str] = None
    estado: Optional[bool] = False

    
class UserResponse(UserBase):  # <- Para respuestas API
    id: int
    creacion: Optional[datetime] = None
    
    # <- Pydantic v2+ convierte SQLAlchemy -> JSON
    class Config:
        from_attributes = True

class UserCreate(UserBase):
    pass

