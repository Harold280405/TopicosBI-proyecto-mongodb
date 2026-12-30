from connect import db

libros = db.libros

# delete_one
print("\n--- DELETE ONE ---")

res = libros.delete_one({'titulo': 'Algún título'})
print(res.deleted_count)

# delete_many: eliminar donde stock sea menor o igual a 0
print("\n--- DELETE MANY ---")

res2 = libros.delete_many({'stock': {'$lte': 0}})
print('Eliminados:', res2.deleted_count)

# Vaciar colección
# res3 = libros.delete_many({})
# print('Total eliminados:', res3.deleted_count)