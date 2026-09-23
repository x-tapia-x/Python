def sumar(*args):
	resultado = 0
	for argumento in args:
		resultado += argumento
	return resultado


def funcion3(semilla=1, **kwargs):
	resultado = semilla
	for valor in kwargs.values():
		resultado -= valor
	return resultado


print(sumar(2))
print(sumar(2, 3, 4))
print(funcion3())
print(funcion3(semilla=3, a=4, b=5))
print(funcion3(a=4, b=5))
