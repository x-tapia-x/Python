"""
GUÍA PRÁCTICA PYTHON — 03. TIPOS DE DATOS SECUENCIA
Basado en: "3. Tipos de datos secuencia.pdf"
"""

print("\n=== 1. LISTAS ===")

# Las listas son ordenadas, permiten repetidos y distintos tipos.
# Son MUTABLES: podemos modificar su contenido.
lista = [1, "dos", [3, 4], True]
print(lista)

numeros = [1, 4, 9, 16, 25]
print(numeros[0])    # primer elemento: 1
print(numeros[-1])   # último elemento: 25
print(numeros[-3:])  # [9, 16, 25]

# list() crea una lista vacía o convierte una secuencia en lista.
print(list())          # []
print(list("Python"))  # ['P', 'y', 't', 'h', 'o', 'n']


print("\n=== 2. INDEXACIÓN Y SUBLISTAS (SLICING) ===")

letras = ["P", "y", "t", "h", "o", "n"]
# lista[inicio:fin:paso]; el índice fin NO se incluye.
print(letras[1:4])    # ['y', 't', 'h']
print(letras[1:1])    # []
print(letras[:-3])    # ['P', 'y', 't'] (los tres últimos quedan fuera)
print(letras[:])      # todos
print(letras[0:6:2])  # ['P', 't', 'n']
print(letras[::-1])   # lista invertida


print("\n=== 3. FUNCIONES Y OPERACIONES QUE NO MODIFICAN LA LISTA ===")

valores = [1, 2, 2, 3]
print(len(valores))       # 4: cantidad de elementos
print(min(valores))       # 1: mínimo
print(max(valores))       # 3: máximo
print(sum(valores))       # 8: suma
print(3 in valores)       # True: pertenencia
print(8 not in valores)   # True: no pertenece
print(valores.index(2))   # 1: índice de la primera aparición
print(valores.count(2))   # 2: número de apariciones
print(all(valores))       # True: todos son truthy
print(any([0, False, 3 < 2]))  # False: ninguno es verdadero

# sorted() devuelve una NUEVA lista ordenada, no modifica la original.
desordenada = [5, 2, 8, 1]
ordenada = sorted(desordenada)
print(ordenada)
print(desordenada)  # sigue igual


print("\n=== 4. OPERACIONES QUE MODIFICAN LA LISTA ===")

a = [1, 3]
b = [2, 4, 6]

a.append(5)       # añade UN elemento al final
print(a)          # [1, 3, 5]

a.extend([7, 8])  # añade varios elementos de una secuencia
print(a)          # [1, 3, 5, 7, 8]

a.insert(1, 99)   # inserta 99 en el índice 1
print(a)

a.remove(99)      # elimina la primera aparición del VALOR 99
print(a)

ultimo = b.pop()  # elimina y devuelve el último elemento
print("Quitado:", ultimo)
primero = b.pop(0)  # también podemos indicar el índice
print("Quitado:", primero)
print("Queda:", b)

c = a + b         # concatenación: crea una lista nueva
print(c)

c.sort()          # ordena la propia lista (la modifica)
print(c)
c.reverse()       # invierte la propia lista
print(c)

# Diferencia fundamental:
# remove(valor) elimina por valor.
# pop(indice) elimina por posición y DEVUELVE lo eliminado.
# append(x) añade un elemento.
# extend(secuencia) añade cada elemento de la secuencia.


print("\n=== 5. COPIA POR REFERENCIA Y COPIA INDEPENDIENTE ===")

original = [1, 2, 3]
referencia = original  # NO crea otra lista: ambas variables apuntan a la misma.
referencia.append(4)
print("Original:", original)       # [1, 2, 3, 4]
print("Referencia:", referencia)   # [1, 2, 3, 4]

original = [1, 2, 3]
copia = list(original)  # crea otra lista independiente (copia superficial)
copia.append(4)
print("Original:", original)  # [1, 2, 3]
print("Copia:", copia)        # [1, 2, 3, 4]


print("\n=== 6. LISTAS ANIDADAS / MULTIDIMENSIONALES ===")

letras = ["a", "b", "c"]
numeros = [1, 2, 3]
matriz = [letras, numeros]
print(matriz)
print(matriz[0])       # primera sublista
print(matriz[0][1])    # segundo elemento de la primera sublista: b

# Recorrer una matriz con dos bucles.
for fila in matriz:
    for elemento in fila:
        print(elemento)


print("\n=== 7. TUPLAS ===")

# Las tuplas son ordenadas, permiten repetidos y son INMUTABLES.
tupla = ("Ana", 12, 2, 1999)
print(tupla)
print(tupla[0])
print(tupla[-1])
print(len(tupla))
print("Ana" in tupla)
print(tupla + ("Madrid",))  # concatenación; coma necesaria en tupla de un elemento
print(tupla * 2)            # repetición
print(tupla.count(12))

# Una tupla de un solo elemento necesita coma: (5,)
una = (5,)
print(type(una))

# Conversión de lista a tupla y de tupla a lista.
print(tuple([1, 2, 3]))
print(list((1, 2, 3)))

# Desempaquetado: cada variable recibe una posición.
nombre, dia, mes, anio = tupla
print(nombre, dia, mes, anio)

# Una tupla no permite tupla[0] = otro_valor.


print("\n=== 8. RANGE ===")

# range(inicio, fin, paso): fin no se incluye.
print(list(range(10)))          # 0 a 9
print(list(range(1, 11)))       # 1 a 10
print(list(range(0, 30, 5)))    # 0, 5, 10, 15, 20, 25
print(list(range(0, 10, 3)))    # 0, 3, 6, 9
print(list(range(0, -5, -1)))   # 0, -1, -2, -3, -4

rango = range(1, 11, 2)
print(rango.start)  # 1
print(rango.stop)   # 11
print(rango.step)   # 2
print(len(rango), min(rango), max(rango), sum(rango))


print("\n=== 9. CONJUNTOS (set) ===")

# Los conjuntos no mantienen posiciones de índice y eliminan duplicados.
conjunto = {1, 2, 2, 3, 3, 4}
print(conjunto)  # {1, 2, 3, 4}; el orden de impresión puede variar

# Para crear un set vacío: set(). {} crea un diccionario vacío.
vacio = set()
print(type(vacio))

# Crear set desde una lista: útil para eliminar duplicados.
datos = ["Python", "SQL", "Python", "HTML"]
unicos = set(datos)
print(unicos)

colores = {"rojo", "azul"}
colores.add("verde")        # añade un elemento
colores.update(["negro", "blanco"])  # añade varios
print(colores)

colores.remove("rojo")      # elimina; da error si no existe
colores.discard("rosa")     # elimina si existe; no da error si falta
print(colores)

# pop() elimina y devuelve un elemento arbitrario del conjunto.
# No debemos asumir cuál será, porque el conjunto no tiene índices.
elemento = colores.pop()
print("Eliminado:", elemento)

print("azul" in colores)
print("rosa" not in colores)


print("\n=== 10. OPERACIONES ENTRE CONJUNTOS ===")

A = {1, 2, 3, 4}
B = {3, 4, 5}

print(A | B)  # unión: elementos de A o B -> {1,2,3,4,5}
print(A & B)  # intersección: comunes -> {3,4}
print(A - B)  # diferencia: están en A y no en B -> {1,2}
print(A ^ B)  # diferencia simétrica: están en uno u otro, no en ambos

# frozenset es un conjunto INMUTABLE.
inmutable = frozenset([1, 2, 2, 3])
print(inmutable)
# inmutable.add(4)  # AttributeError: no se puede modificar
