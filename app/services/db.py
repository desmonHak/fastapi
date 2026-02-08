from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

engine = create_engine(
    'sqlite:///keywords.sqlite',
    connect_args={"check_same_thread": False}  # Solo para SQLite
)
"""
Una vez creado el engine, lo siguiente que debes hacer para trabajar con 
SQLAlchemy es crear una sesión. Una sesión viene a ser como una transacción, 
es decir, un conjunto de operaciones de base de datos que, bien se ejecutan 
todas de forma atómica, bien no se ejecuta ninguna (si ocurre un fallo en 
alguna de las operaciones).

Desde el punto de vista de SQLAlchemy, una sesión registra una lista de 
objetos creados, modificados o eliminados dentro de una misma transacción, 
de manera que, cuando se confirma la transacción, se reflejan en base de 
datos todas la operaciones involucradas (o ninguna si ocurre cualquier error).

Para crear una sesión se utiliza el método factoría sessionmaker() 
asociado a un engine. Después de crear la factoría, objeto Session, hay 
que hacer llamadas a la misma para obtener las sesiones, objeto session.

Los modelos son las clases que representan las tablas de base de datos.
En el ejemplo tenemos la tabla producto, por tanto, dado que estamos usando 
un ORM, tenemos que crear el modelo (o clase) equivalente a la misma.

Para que se pueda realizar el mapeo de forma automática de una clase a una 
tabla, y viceversa, vamos a utilizar una clase base en los modelos que 
implementa toda esta lógica.
"""
SessionLocal = sessionmaker(
    autocommit=False, 
    autoflush=False, 
    bind=engine
)

"""
Al final del mismo hemos creado una clase llamada Base con el método 
declarative_base(). Esta clase será de la que hereden todos los modelos 
y tiene la capacidad de realizar el mapeo correspondiente a partir de la 
metainformación (atributos de clase, nombre de la clase, etc.) que encuentre, 
precisamente, en cada uno de los modelos.
"""

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()