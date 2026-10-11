def factorial(n):
	"""Calcula el factorial de un número"""
	resultado = 1
	for i in range(1, n + 1):
		resultado *= i
	return resultado


def operar(a, b):
	global suma
	suma = a + b
	resta = a - b
	return suma, resta


print("Resultado de operar:", operar(10, 3))
print("Suma fuera de la función:", suma)
try:
	print("Resta fuera de la función:", resta)
except NameError as error:
	print("Error:", error)



PI = 3.1415


def area(radio):
	return PI * radio ** 2
print("Área de un círculo con radio 5:", area(5))