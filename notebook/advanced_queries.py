from connect import db

libros = db.libros

# $and implícito
print("\n--- OPERADOR AND ---")

for doc in libros.find({
    'autor': 'Cervantes',
    'anio': {'$lte': 1615}
}):
    print(doc)

# $or
print("\n--- OPERADOR OR ---")

for doc in libros.find({
    '$or': [
        {'autor': 'Cervantes'},
        {'anio': {'$gte': 1900}}
    ]
}):
    print(doc)

# $not
print("\n--- OPERADOR NOT ---")

for doc in libros.find({
    'anio': {'$not': {'$gte': 2000}}
}):
    print(doc)

# $nor
print("\n--- OPERADOR NOR ---")

for doc in libros.find({
    '$nor': [
        {'anio': {'$lt': 1500}},
        {'stock': 0}
    ]
}):
    print(doc)

    # $all: contiene todas las categorías indicadas
print("\n--- OPERADOR ALL ---")

print(list(libros.find({
    'categorias': {'$all': ['novela', 'historia']}
})))

# $size: arrays con longitud exacta
print("\n--- OPERADOR SIZE ---")

print(list(libros.find({
    'categorias': {'$size': 2}
})))

# $elemMatch: filtro complejo en elementos del array
print("\n--- OPERADOR ELEMMATCH ---")

print(list(libros.find({
    'reseñas': {
        '$elemMatch': {
            'usuario': 'juan',
            'puntos': {'$gte': 4}
        }
    }
})))

# Documentos embebidos
print("\n--- DOCUMENTOS EMBEBIDOS ---")

print(list(libros.find({
    'editor.nombre': 'Santillana'
})))

# Expresiones regulares
print("\n--- EXPRESIONES REGULARES ---")

for doc in libros.find({
    'titulo': {'$regex': '^La', '$options': 'i'}
}):
    print(doc)

    # Ordenar por año descendente, limitar 5, saltar 2
print("\n--- ORDENAMIENTO, LIMITES Y SALTOS ---")

for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])

# Contar documentos
print("\n--- CONTEO DE DOCUMENTOS ---")

count = libros.count_documents({
    'anio': {'$gte': 1900}
})

print('Cantidad:', count)