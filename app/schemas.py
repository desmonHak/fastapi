from pydantic   import BaseModel
from typing     import Optional
from datetime   import datetime

class User(BaseModel):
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
