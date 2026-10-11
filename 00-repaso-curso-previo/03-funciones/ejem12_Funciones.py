""" Definición y llamada de funciones """
# Para definir una función en Python, utilizamos la palabra clave def seguida del nombre de la función y paréntesis. 
# Opcionalmente, podemos especificar parámetros dentro de los paréntesis. 
# El bloque de código de la función se indenta después de los dos puntos.
# Para llamar a una función, simplemente escribimos el nombre de la función seguido de paréntesis:
def saludo():
    print("¡Hola, mundo!")

saludo()  # Imprime "¡Hola, mundo!"

""" Parámetros y argumentos """
# Las funciones pueden aceptar parámetros, que son valores que se pasan a la función cuando se la llama. 
# Los parámetros se especifican dentro de los paréntesis en la definición de la función.
def saludo(nombre):
    print(f"¡Hola, {nombre}!")

# Al llamar a la función, proporcionamos los argumentos correspondientes a los parámetros:

saludo("Juan")  # Imprime "¡Hola, Juan!"
saludo("María")  # Imprime "¡Hola, María!"

""" Valores de retorno """
# Las funciones pueden devolver valores utilizando la palabra clave return. 
# El valor de retorno puede ser utilizado por el código que llama a la función. 
def suma(a, b):
    return a + b

resultado = suma(3, 4)
print(resultado)  # Imprime 7

""" Funciones anónimas (lambda) """
# Python permite crear funciones anónimas o funciones lambda, que son funciones sin nombre definidas en una sola línea. 
# Se utilizan comúnmente para funciones pequeñas y concisas.
cuadrado = lambda x: x ** 2
print(cuadrado(5))  # Imprime 25

""" Alcance de las variables (local vs. global) """
# Las variables definidas dentro de una función tienen un alcance local, lo que significa que solo son accesibles dentro de la función. 
# Por otro lado, las variables definidas fuera de cualquier función tienen un alcance global y pueden ser accedidas desde cualquier parte del programa.
def funcion():
    variable_local = 10
    print(variable_local)  # Accesible dentro de la función

variable_global = 20

def funcion2():
    print(variable_global)  # Accesible desde cualquier lugar

funcion()  # Imprime 10
funcion2()  # Imprime 20
print(variable_global)  # Imprime 20
## print(variable_local)  # Genera un error, la variable no está definida en este alcance.

""" Funciones con número variable de argumentos """
# Python permite definir funciones que acepten un número variable de argumentos.
# Esto se logra utilizando el operador * antes del nombre del parámetro.
def suma_variable(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total


print(suma_variable(1, 2, 3))  # Imprime 6
print(suma_variable(4, 5, 6, 7))  # Imprime 22
# Las funciones son una herramienta fundamental en la programación y nos permiten estructurar y modularizar nuestro código. 
# Con la capacidad de definir funciones personalizadas, 
# podemos encapsular tareas específicas y reutilizarlas en diferentes partes de nuestro programa.
# Además de las funciones definidas por el usuario, 
# Python también proporciona una amplia gama de funciones incorporadas que podemos utilizar directamente, 
# como print(), len(), range(), entre otras.