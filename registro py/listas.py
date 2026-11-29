print("=== Manejo de listas en Python ===")

# 1. Crear una lista vacía
productos = []
print("Lista vacía:", productos)

# 2. Agregar elementos
productos.append("Arroz")
productos.append("Leche")
productos.append("Pan")

print("Lista de productos:", productos)

# 3. Acceder a los elementos
print("Primer producto:", productos[0])
print("Segundo producto:", productos[1])
print("Tercer producto:", productos[2])

# 4. Modificar un elemento
productos[1] = "Huevos"

print("Lista modificada:", productos)

# 5. Eliminar un elemento
productos.remove("Pan")

print("Lista final:", productos)

print("Fin.")