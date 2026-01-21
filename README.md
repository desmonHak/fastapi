# FASTAPI

----

La primera forma de ejecutar nuestro codigo es la siguiente:
![1](./img/image1.png)

La segunda es esta, pero solo funciona si añadimos las siguientes lineas de inicio:
![2](./img/image2.png)

```python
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



if __name__ == "__main__":
    run("main:app", port=8000, reload=True)
```

----

En cualquier caso, una vez ejecutado podemos acceder a la doc de nuestra API, aunque aun no contiene nada:
![alt text](image.png)


Para añadir rutas (end-points) donde el usuario pueda pedir informacion, debemos usar los decoradores `app.get`, `app.post` y asi consecutivamente se indicara ``app.`` + ***el nombre del tipo de peticion HTTP que aceptara la ruta***:

```python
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
```

Como se observa en el codigo, en el decorador ponemos el nombre de la ruta que ocupara, y debajo creamos una funcion donde al final, devolver un dato si es una peticion ``GET``, ``POST`` o etc. Tambien podemos solicitar datos para nuestro end-point, como hacemos en ``/ruta2``

Si entramos a la documentacion [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs), podremos ver nuestros nuevos end-point y hacer las solicitudes para verificar que funciona:

![alt text](./img/image4.png)

En el caso de post nos pedira ingresar los datos indicados:
![alt text](./img/image5.png)

El siguiente paso será definir un modelo para trabajar con los datos. Para ello, se usa ``pydantic`` (``BaseModel``). ``Pydantic`` es una biblioteca de Python. Podemos buscar en el navegador: ``pydantic fastapi``. Vamos a crear un modelo de usuario

```python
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
```

El modelo funcionara como un contenedor de datos, aqui asociamos todos los campos de nuestra entidad bajo el nombre se usuario (``User``)`, esto es un ejemplo, tu puedes hacer un modelo con los datos y nombre que quieras.

En este caso modificamos la ``ruta2`` para aplicar el modelo:

```python
usuarios = []
@app.post("/ruta2")
def ruta2(user: User):
    print(user.model_dump())
    usuarios.append(user)
    return {
        "message": "¡Hola desde la ruta 2 usuario " + user.__str__() + "!"
    }
```

Ahora si accedemos a la documentacion, podremos ver que si vamos a nuestro end-point, habra cambiado:
![alt text](./img/image6.png)
Ahora podemos meter datos en formato JSON y nos respondera con los mismos.

Ahora, podemos añadir al mismo end-point soporte para distintos tipos de peticiones HTTP, voy a renombrear el end-point `ruta2` a `user` y vamos añadir soporte para que la misma ruta permita crear y obtener usuarios:

```python
usuarios = []
@app.post("/user")
def crear_usuario(user: User):
    print(user.model_dump())
    usuarios.append(user)
    return {
        "message": "¡Hola desde la ruta 2 usuario " + user.__str__() + "!"
    }
    
@app.get("/user")
def obtener_usuarios():
    return usuarios
```

Ahora nuestro end-point `user` permite crear usuarios si usamos una peticion ``POST`` y permite obtenerlos si usamos una peticion ``GET``.

Ahora mismo todos los campos son obligatorio, pero podemos hacer campos opcionales usando `Optional`:

```python
class User(BaseModel):
    id:             int = None
    nombre:         str
    apellido:       str
    direccion:      Optional[str] # Parametro opcional
    telefono:       int
    creacion_user:  datetime = datetime.now()
```

## Como devolver y buscar un usuario de la lista

En el post indicamos el nombre del parametro redibir, y buscamos:

```python
@app.post("/user/{user_id}")
def obtener_usuario_id(user_id: int):
    for user in usuarios:
        # se podria usar user["id"] en lugar de user.id en teoria
        if user.id == user_id: 
            return {"user": user}
    return {"message": "Usuario no encontrado"}

if __name__ == "__main__":
    run("main:app", port=8000, reload=True)
```

----
