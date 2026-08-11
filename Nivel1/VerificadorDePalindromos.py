def es_palindromo(valor):
    # 1. Convertir el valor a texto
    cadena = str(valor);
    # 2. Invertir el texto
    cadenaInv = ""
    for char in cadena:
        cadenaInv = char + cadenaInv;
    # 3. Comparar el texto original con el invertido
    return cadena == cadenaInv;


print(es_palindromo("oso"))       # True
print(es_palindromo("hola"))      # False
print(es_palindromo(121))         # True
print(es_palindromo(123))         # False
print(es_palindromo("reconocer")) # True
print(es_palindromo("radar"))     # True
print(es_palindromo(""))          # True
print(es_palindromo("a"))         # True
print(es_palindromo(0))           # True
print(es_palindromo(1221))        # True
print(es_palindromo(-121))        # False


