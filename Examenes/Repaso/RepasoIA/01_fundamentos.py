"""
GUÍA PRÁCTICA PYTHON — 01. FUNDAMENTOS DEL LENGUAJE
Basado en: "1. Fundamentos del lenguaje.pdf"

Ejecuta este archivo completo o copia cada bloque en tu editor.
Los comentarios explican qué hace cada instrucción y cuándo usarla.
"""

print("\n=== 1. VARIABLES, COMENTARIOS Y TIPOS ===")

# En Python no hace falta declarar previamente una variable.
nombre:str = "Ana"       # str: cadena de texto
edad:int = 20            # int: entero
altura:float = 1.68        # float: número decimal
es_estudiante:bool = True # bool: verdadero/falso
sin_dato = None      # NoneType: ausencia de valor

print(nombre, edad, altura, es_estudiante, sin_dato)

# type() indica el tipo de un objeto.
print(type(edad))       # <class 'int'>
print(type(nombre))     # <class 'str'>

# isinstance(valor, tipo) comprueba si pertenece a un tipo.
print(isinstance(edad, int))       # True
print(isinstance(nombre, str))    # True
print(isinstance(altura, int))    # False

# El tipado es dinámico: una variable puede referenciar otro tipo.
dato = 5
print(type(dato))  # int
dato = "cinco"
print(type(dato))  # str

# Los nombres distinguen mayúsculas y minúsculas: edad y Edad son distintos.
# Convención habitual: nombres_en_minusculas. Constantes: MAYUSCULAS.
PI = 3.14159

# del elimina una variable.
temporal = 10
del temporal
# print(temporal)  # NameError: ya no existe


print("\n=== 2. LITERALES NUMÉRICOS Y OPERACIONES ===")

entero:int = 25
decimal:int = 3.5
binario = 0b1010       # 10 en decimal
octal = 0o12           # 10 en decimal
hexadecimal = 0xA      # 10 en decimal
cientifico = 1.5e3     # 1500.0
complejo = 1 + 2j
print(entero, decimal, binario, octal, hexadecimal, cientifico, complejo)
binario: int = int("1010", 2)     # 10 (no necesita el prefijo '0b', aunque lo acepta)
octal: int = int("12", 8)         # 10
hexadecimal: int = int("A", 16)   # 10
print(entero, decimal, binario, octal, hexadecimal, cientifico, complejo)

a, b = 17, 5  # asignación múltiple
print("Suma:", a + b)            # 22
print("Resta:", a - b)           # 12
print("Multiplicación:", a * b)  # 85
print("División:", a / b)        # 3.4 (siempre float)
print("División entera:", a // b)# 3
print("Resto:", a % b)           # 2
print("Potencia:", a ** 2)       # 289

# Operadores abreviados de asignación.
puntos = 10
puntos += 2   # puntos = puntos + 2
puntos -= 1
puntos *= 3
puntos /= 3
puntos //= 2
puntos %= 4
puntos **= 2
print("Puntos:", puntos)

# Funciones numéricas de los apuntes.
print(abs(-8))          # 8: valor absoluto
print(divmod(17, 5))    # (3, 2): cociente entero y resto
print(bin(10))          # '0b1010'
print(oct(10))          # '0o12'
print(hex(10))          # '0xa'
print(pow(2, 3))        # 8: potencia
print(round(7.567, 1))  # 7.6: redondeo a 1 decimal


print("\n=== 3. CADENAS (str) ===")

texto = "Python"
print(texto[0])     # P: primer carácter (índice 0)
print(texto[-1])    # n: último carácter
print(texto[1:4])   # yth: desde índice 1 hasta antes del 4
print(texto[:3])    # Pyt: desde el principio
print(texto[2:])    # thon: hasta el final
print(texto[:-2])   # Pyth: excluye los dos últimos
print(texto[:])     # copia lógica de toda la cadena
print(texto[::2])   # Pto: de dos en dos
print(texto[::-1])  # nohtyP: cadena invertida

# Las cadenas son INMUTABLES: no se puede hacer texto[0] = "p".
# Para cambiarla, se crea otra cadena.
texto = "p" + texto[1:]
print(texto)

# Concatenar (+) y repetir (*).
saludo = "Hola " + nombre
print(saludo)
print("ja" * 3)  # jajaja

# Métodos de cadenas: devuelven una cadena nueva, no modifican la original.
frase = "  hola mundo desde python  "
print(frase.upper())       # MAYÚSCULAS
print(frase.lower())       # minúsculas
print(frase.title())       # Inicial De Cada Palabra
print(frase.strip())       # quita espacios de los extremos
print(frase.split())       # separa por espacios -> lista
print("rojo,azul,verde".split(","))  # separa usando coma

# join une una secuencia de cadenas poniendo un separador entre ellas.
palabras = ["Me", "gusta", "Python"]
print(" ".join(palabras))  # Me gusta Python
print("-".join(palabras))  # Me-gusta-Python

# len, min y max también funcionan con cadenas.
print(len("Python"))  # 6
print(min("abc"))     # a
print(max("abc"))     # c

# chr convierte código Unicode a carácter; ord hace lo contrario.
print(chr(97))   # a
print(ord("a"))  # 97

# Caracteres especiales: \n salto de línea, \t tabulador, \\ barra invertida.
print("Primera línea\nSegunda línea")
print("Nombre:\tAna")


print("\n=== 4. CONVERSIÓN DE TIPOS ===")

# int(), float() y complex() convierten valores compatibles.
print(int(7.9))          # 7: elimina la parte decimal, no redondea
print(int("345"))        # 345
print(float(1))          # 1.0
print(float("1.25"))     # 1.25
print(complex(2))        # (2+0j)
print(complex(2, 3))     # (2+3j)

# OJO: int("12.5") produce ValueError. Primero habría que convertir a float.
print(int(float("12.5")))  # 12

# str() convierte a texto.
numero = 25
print("Tengo " + str(numero) + " años")


print("\n=== 5. OPERADORES DE COMPARACIÓN, LÓGICOS Y PERTENENCIA ===")

x, y = 8, 5
print(x == y)  # False: igual
print(x != y)  # True: distinto
print(x > y)   # True
print(x >= y)  # True
print(x < y)   # False
print(x <= y)  # False

# and: ambas condiciones deben ser verdaderas.
# or: basta con que una sea verdadera.
# not: invierte el valor lógico.
print(x > 0 and y > 0)  # True
print(x < 0 or y > 0)   # True
print(not (x > y))      # False

# in / not in comprueban pertenencia.
print("Py" in "Python")       # True
print(3 in [1, 2, 3])          # True
print("rojo" not in ["azul"]) # True

# all: True si todos son verdaderos (también si la colección está vacía).
# any: True si al menos uno es verdadero.
print(all([True, 1, "ok"]))  # True
print(all([True, 0, True]))  # False
print(any([False, 0, True])) # True
print(any([False, 0]))       # False

# is / is not comprueban identidad (si es el MISMO objeto), no igualdad de contenido.
lista1 = [1, 2]
lista2 = [1, 2]
lista3 = lista1
print(lista1 == lista2)  # True: mismo contenido
print(lista1 is lista2)  # False: objetos distintos
print(lista1 is lista3)  # True: misma lista
# Para comparar con None, es habitual escribir: valor is None.


print("\n=== 6. OPERADORES A NIVEL DE BIT ===")

# Se aplican a la representación binaria de enteros.
m, n = 6, 3  # 6=110, 3=011
print(m & n)   # AND -> 2 (010)
print(m | n)   # OR  -> 7 (111)
print(m ^ n)   # XOR -> 5 (101)
print(m << 1)  # desplaza a la izquierda -> 12
print(m >> 1)  # desplaza a la derecha -> 3
print(~m)      # invierte bits; en Python da -7


print("\n=== 7. ENTRADA Y SALIDA ===")

# input() SIEMPRE devuelve una cadena (str).
# Para operar como número, hay que convertirlo.
# Estas líneas se dejan comentadas para que el archivo pueda ejecutarse sin interacción:
# nombre_usuario = input("¿Cómo te llamas? ")
# edad_usuario = int(input("¿Cuántos años tienes? "))
# print("Hola", nombre_usuario, "tienes", edad_usuario)

# print admite varios valores separados por espacios por defecto.
print("A", "B", "C")
print("A", "B", "C", sep="-")       # A-B-C
print("Hola", end=" ")
print("mundo")                      # Hola mundo

# Formato moderno recomendado: f-strings.
producto = "mesa"
cantidad = 3
precio = 19.956
print(f"{cantidad} unidades de {producto}")
print(f"Precio: {precio:.2f} euros")  # 19.96: dos decimales

# format() de los apuntes: por posición o por nombre.
print("Un {} vale {} {}".format("€", 1.12, "$"))
print("{nombre} tiene {edad} años".format(nombre="Ana", edad=20))
print("|{:>10}|".format("hola"))  # alineación derecha
print("|{:^10}|".format("hola"))  # centrado
print("{:8.2f}".format(3.14159))   # ancho 8, dos decimales

# Formato antiguo que aparece en los apuntes.
print("Producto %s, cantidad=%d, precio=%.2f" % ("mesa", 3, 19.956))


print("\n=== 8. AYUDA ===")
# En una consola interactiva puedes usar:
# help()       -> abre la ayuda interactiva
# help(print)  -> ayuda de print
# type(objeto) -> tipo de un objeto
