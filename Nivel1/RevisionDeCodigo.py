def encontrar_maximo(array):
    if not array:
        return None

    mayor = array[0]

    for num in array:
        if num > mayor:
            mayor = num

    return mayor


def encontrar_minimo(array):
    if not array:
        return None

    menor = array[0]

    for num in array:
        if num < menor:
            menor = num

    return menor


def longitud_cadena(cadena):
    contador = 0

    for caracter in cadena:
        contador += 1

    return contador

print(encontrar_maximo([4, 8, 1, 9, 3]))      # 9
print(encontrar_maximo([-5, -2, -10, -1]))    # -1
print(encontrar_maximo([7]))                  # 7
print(encontrar_maximo([]))                   # None

print(encontrar_minimo([4, 8, 1, 9, 3]))      # 1
print(encontrar_minimo([-5, -2, -10, -1]))    # -10
print(encontrar_minimo([7]))                  # 7
print(encontrar_minimo([]))                   # None

print(longitud_cadena("Hola mundo"))          # 10
print(longitud_cadena("Hola"))                # 4
print(longitud_cadena(""))                    # 0
print(longitud_cadena("a"))                   # 1