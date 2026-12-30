from connect import db
from bson.objectid import ObjectId

libros = db.libros

# Encontrar todos
print("\n--- TODOS LOS LIBROS ---")

for doc in libros.find():
    print(doc)

# Filtrar por autor
print("\n--- FILTRAR POR AUTOR ---")

for doc in libros.find({'autor': 'Gabriel García Márquez'}):
    print(doc['titulo'], doc['anio'])

# Operadores de comparación
# Mayor o igual a 1950
print("\n--- LIBROS PUBLICADOS DESDE 1950 ---")

for doc in libros.find({'anio': {'$gte': 1950}}):
    print(doc['titulo'], doc['anio'])

# Buscar por ObjectId
_example_id = ObjectId('000000000000000000000000')

# libros.find_one({'_id': _example_id})