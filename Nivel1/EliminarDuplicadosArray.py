def eliminar_duplicados(array):
    elementos_unicos = []

    for elemento in array:
        if elemento not in elementos_unicos:
            elementos_unicos.append(elemento)

    return elementos_unicos


# Pruebas normales
print(eliminar_duplicados([1, 2, 2, 3, 4, 4, 5]))
print(eliminar_duplicados(["manzana", "pera", "manzana", "uva"]))

# Caso sin duplicados
print(eliminar_duplicados([1, 2, 3, 4]))

# Caso con todos duplicados
print(eliminar_duplicados([7, 7, 7, 7]))

# Caso límite: lista vacía
print(eliminar_duplicados([]))

# Caso con diferentes tipos de datos
print(eliminar_duplicados([1, "1", 1, True, "hola", "hola"]))