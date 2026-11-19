"""
GUÍA PRÁCTICA PYTHON — 02. CONTROL DE FLUJO Y FUNCIONES
Basado en: "2. Control de flujo.pdf"
"""

print("\n=== 1. IF: ALTERNATIVA SIMPLE ===")

numero = -4
if numero < 0:
    print("El número es negativo")
# Si la condición es False, no se ejecuta el bloque.


print("\n=== 2. IF / ELSE: ALTERNATIVA DOBLE ===")

edad = 17
if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")


print("\n=== 3. IF / ELIF / ELSE: VARIAS ALTERNATIVAS ===")

nota = 7
if nota >= 9:
    print("Sobresaliente")
elif nota >= 7:
    print("Notable")
elif nota >= 5:
    print("Aprobado")
else:
    print("Suspenso")

# IMPORTANTE: las condiciones se comprueban en orden.
# En cuanto una se cumple, las siguientes ya no se evalúan.


print("\n=== 4. IF REDUCIDO (OPERADOR TERNARIO) ===")

idioma = "es"
saludo = "HOLA" if idioma == "es" else "HELLO"
print(saludo)

# Forma: valor_si_verdadero if condicion else valor_si_falso


print("\n=== 5. MATCH / CASE ===")

opcion = 2
match opcion:
    case 1:
        print("Nuevo")
    case 2:
        print("Guardar")
    case 3:
        print("Salir")
    case _:
        print("Opción desconocida")  # _ es el caso por defecto

# Varios valores en un mismo caso, separados por |
dia = 6
match dia:
    case 6 | 7:
        print("Fin de semana")
    case _:
        print("Día laborable")

# Match también puede reconocer la estructura de una lista.
datos = [10, 20]
match datos:
    case [x, y]:
        print("Dos elementos:", x, y)
    case [x, y, z]:
        print("Tres elementos:", x, y, z)
    case _:
        print("Otra estructura")

# Un caso puede incluir una condición adicional (guard).
valor = 10
match valor:
    case 10 if valor % 2 == 0:
        print("Es 10 y además par")
    case 10:
        print("Es 10")
    case _:
        print("No es 10")


print("\n=== 6. WHILE ===")

# while repite mientras la condición sea True.
contador = 1
while contador <= 5:
    print("Vuelta", contador)
    contador += 1  # MUY IMPORTANTE: modificar la variable para evitar bucle infinito.
else:
    print("El while terminó normalmente")

# Ejemplo típico: repetir hasta que se cumpla una condición.
clave = ""
intentos = 0
while clave != "python" and intentos < 3:
    # En un examen interactivo podría usarse input().
    clave = "python" if intentos == 2 else "incorrecta"
    intentos += 1
print("Intentos:", intentos)


print("\n=== 7. FOR Y RANGE ===")

# for recorre los elementos de una secuencia.
for letra in "SOL":
    print(letra)

for nombre in ["Ana", "Luis", "Eva"]:
    print("Hola", nombre)

# range(fin): empieza en 0 y llega hasta fin-1.
for i in range(5):
    print(i, end=" ")  # 0 1 2 3 4
print()

# range(inicio, fin): fin no se incluye.
for i in range(1, 5):
    print(i, end=" ")  # 1 2 3 4
print()

# range(inicio, fin, paso).
for i in range(2, 11, 2):
    print(i, end=" ")  # 2 4 6 8 10
print()

# Paso negativo para contar hacia atrás.
for i in range(5, 0, -1):
    print(i, end=" ")  # 5 4 3 2 1
print()

# else en for se ejecuta si el bucle termina sin break.
for numero in range(3):
    print(numero)
else:
    print("Terminó sin break")


print("\n=== 8. BREAK Y CONTINUE ===")

# break termina por completo el bucle.
for numero in range(1, 10):
    if numero == 5:
        break
    print(numero)  # 1, 2, 3, 4

# continue salta el resto de esta vuelta y pasa a la siguiente.
for numero in range(1, 6):
    if numero == 3:
        continue
    print(numero)  # 1, 2, 4, 5

# Si un bucle termina con break, su else NO se ejecuta.
for numero in range(5):
    if numero == 2:
        break
else:
    print("Esto no se mostrará")


print("\n=== 9. ZIP: RECORRER VARIAS SECUENCIAS ===")

numeros = [1, 2, 3, 4]
nombres = ["Ana", "Juan", "Pepe"]
for numero, nombre in zip(numeros, nombres):
    print(numero, nombre)

# zip termina al agotarse la secuencia MÁS CORTA.


print("\n=== 10. FUNCIONES: DEF, PARÁMETROS Y RETURN ===")

# def define una función. El código interior se ejecuta al llamarla.
def saludar(nombre):
    """Muestra un saludo."""
    print("Hola", nombre)

saludar("Ana")
saludar("Luis")


def sumar(a, b):
    resultado = a + b
    return resultado  # devuelve el valor al lugar desde el que se llamó

total = sumar(4, 5)
print("Suma:", total)


def factorial(n):
    """Calcula el factorial de n usando un bucle."""
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

print("Factorial de 5:", factorial(5))  # 120


print("\n=== 11. VARIABLES LOCALES Y GLOBALES ===")

PI = 3.1415  # constante por convención: nombre en mayúsculas

def area_circulo(radio):
    # radio y area son variables locales de la función.
    area = PI * radio ** 2
    return area

print("Área:", area_circulo(2))
# print(area)  # NameError: area solo existe dentro de la función.

# global permite modificar una variable global, aunque suele ser mejor evitarlo.
contador_global = 0
def incrementar():
    global contador_global
    contador_global += 1

incrementar()
print(contador_global)


print("\n=== 12. PARÁMETROS POR DEFECTO Y KEYWORD ===")

def operar(n1, n2, operador="+", mensaje="Resultado: "):
    if operador == "+":
        resultado = n1 + n2
    elif operador == "-":
        resultado = n1 - n2
    else:
        return "Operación no válida"
    return mensaje + str(resultado)

print(operar(5, 7))  # usa valores por defecto
print(operar(5, 7, "-"))
print(operar(5, 7, operador="-", mensaje="La resta es: "))
print(operar(n2=10, n1=3, operador="+"))  # keyword: el orden puede variar

# Regla: parámetros obligatorios antes de los que tienen valor por defecto.


print("\n=== 13. *ARGS: NÚMERO VARIABLE DE ARGUMENTOS ===")

def sumar_varios(*args):
    # args recoge los argumentos posicionales en una tupla.
    resultado = 0
    for numero in args:
        resultado += numero
    return resultado

print(sumar_varios(2))
print(sumar_varios(2, 3, 4))
print(sumar_varios(1, 2, 3, 4, 5))


print("\n=== 14. **KWARGS: ARGUMENTOS CON NOMBRE VARIABLES ===")

def mostrar_datos(**kwargs):
    # kwargs recoge argumentos con nombre en un diccionario.
    for clave, valor in kwargs.items():
        print(clave, "=", valor)

mostrar_datos(nombre="Ana", edad=20, ciudad="Madrid")


print("\n=== 15. DEVOLVER VARIOS RESULTADOS ===")

def calcular(a, b):
    return a + b, a - b, a * b  # realmente devuelve una tupla

suma, resta, producto = calcular(5, 2)  # desempaquetado
print(suma, resta, producto)

resultados = calcular(10, 3)
print(resultados)
