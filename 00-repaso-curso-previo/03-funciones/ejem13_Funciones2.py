""" Otro ejemplo de funcion con número variable de argumentos"""
def calcular_media(*numeros):
    suma = sum(numeros)
    cantidad = len(numeros)
    media = suma / cantidad
    return media

print("Media:", calcular_media(0, 5, 7))

""" Otro ejemplo lambda"""
sumar = lambda x: x + 3
print(sumar(4))
print(sumar(5))