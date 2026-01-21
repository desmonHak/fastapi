# FASTAPI

----

La primera forma de ejecutar nuestro codigo es la siguiente:
![1](./img/image1.png)

La segunda es esta, pero solo funciona si añadimos las siguientes lineas de inicio:
![2](./img/image2.png)

```python
from uvicorn import run
if __name__ == "__main__":
    run("main:app", port=8000, reload=True)
```

----

En cualquier caso, una vez ejecutado podemos acceder a la doc de nuestra API, aunque aun no contiene nada:
![alt text](image.png)

----
