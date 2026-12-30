from connect import db

libros = db.libros

# 1. Agrupar por autor y contar libros
print("\n--- AGRUPAR LIBROS POR AUTOR ---")

pipeline = [
    {'$group': {'_id': '$autor', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
]

for doc in libros.aggregate(pipeline):
    print(doc)

# 2. Desanidar arrays y agrupar por categoría
print("\n--- AGRUPAR POR CATEGORIA ---")

pipeline = [
    {'$unwind': '$categorias'},
    {'$group': {'_id': '$categorias', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
]

for doc in libros.aggregate(pipeline):
    print(doc)

# 3. Lookup para unir con la colección editores
print("\n--- LOOKUP CON COLECCION EDITORES ---")

pipeline = [
    {
        '$lookup': {
            'from': 'editores',
            'localField': 'editor_id',
            'foreignField': '_id',
            'as': 'editor_info'
        }
    },
    {
        '$unwind': {
            'path': '$editor_info',
            'preserveNullAndEmptyArrays': True
        }
    },
    {
        '$project': {
            'titulo': 1,
            'editor_info.nombre': 1
        }
    }
]

for doc in libros.aggregate(pipeline):
    print(doc)