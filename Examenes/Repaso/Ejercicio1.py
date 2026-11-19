def esVocal(letra: str) -> bool:
    vocales = ["A", "E", "I", "O", "U"]
    return letra.upper() in vocales


def estaEnLista(letra: str, lista: list[list]) -> int:
    for i in range(len(lista)):
        if letra.upper() == lista[i][0].upper():
            return i
    return -1


def transformar(lista: list) -> list[()]:
    new_lista = []
    for l in lista:
        new_lista.append(tuple(l))
    return new_lista


c1 = "Bienvenidos sean todos"
c2 = "Hola mundo"

cadena = c2

lista_cadena = list(cadena)
print(lista_cadena)

lista_vocales: list[list] = []
for l in lista_cadena:
    l = l.upper()
    if esVocal(l):
        pos = estaEnLista(l, lista_vocales)
        if pos >= 0:
            veces = lista_vocales[pos][1]
            lista_vocales[pos][1] = veces + 1
        else:
            lista_vocales.append([l, 1])
lista_vocales.sort(key=lambda x: (x[1], x[0]), reverse=True)
# Primero ordena por la cantidad de veces que se repite y luego(en caso de empate) por orden alfabetico
# x seria cada elemento de la lista principal ['I',2] y justo ahi le decimos que ordene primero por el indice 1(los números) y luego por el indice 0(las vocales)
print(lista_vocales)
