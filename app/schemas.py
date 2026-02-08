from .services.db    import *

from sqlalchemy     import  Column, Integer, String,  \
                            Float, Boolean, DateTime, \
                            ForeignKey
from sqlalchemy.orm import relationship

from pydantic       import BaseModel
from typing         import Optional
from datetime       import datetime

"""
Para que se pueda realizar el mapeo automático clase-tabla, la clase 
hereda de la clase Base que creamos en la sección anterior y que se 
encuentra en el módulo db.py. Además, hay que especificar el nombre 
de la tabla a través del atributo de clase __tablename__.

Por otro lado, cada una de las columnas de la tabla tienen su correspondiente 
representación en la clase a través de atributos de tipo Column. En este caso 
concreto, los atributos son los siguientes:id, nombre y precio.

Como puedes observar, SQLAlchemy define distintos tipos de datos para las 
columnas (Integer, String o Numeric, entre otros). En función del dialecto 
seleccionado, estos tipos se mapearán al tipo correcto de la base de datos 
utilizada.
"""
class User(Base): # BaseModel
    __tablename__ = 'user'

    id          = Column(Integer, primary_key=True, autoincrement=True)
    username    = Column(String, nullable=False)
    password    = Column(String, nullable=False)
    apellido    = Column(String)
    direccion   = Column(String)
    telefono    = Column(Integer)
    correo      = Column(String)
    creacion    = Column(
        DateTime, 
        default=datetime.now, 
        onupdate=datetime.now
    )
    estado = Column(Boolean)

    ventas = relationship("Venta", back_populates="user") 
        
    """
    id:             int = None
    nombre:         str
    apellido:       str
    direccion:      Optional[str] # Parametro opcional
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


class Venta(Base):
    __tablename__ = 'venta'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    usuario_id = Column(Integer, ForeignKey('user.id', ondelete="CASCADE"))
    venta = Column(Integer)
    ventas_productos = Column(Integer)
    user = relationship("User", back_populates="ventas")
    