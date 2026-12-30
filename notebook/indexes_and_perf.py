from connect import db

libros = db.libros

# Crear índice simple
print("\n--- INDICE SIMPLE ---")
print(libros.create_index('titulo'))

# Índice compuesto
print("\n--- INDICE COMPUESTO ---")
print(libros.create_index([('autor', 1), ('anio', -1)]))

# Índice en array (multikey)
print("\n--- INDICE MULTIKEY ---")
print(libros.create_index('categorias'))

# Índice único
print("\n--- INDICE UNICO ---")
print(libros.create_index('isbn', unique=True, sparse=True))

# Eliminar índice
print("\n--- ELIMINAR INDICE ---")
libros.drop_index('titulo_1')
print("Indice titulo_1 eliminado correctamente")

# Obtener índices
print("\n--- INDICES EXISTENTES ---")
print(libros.index_information())