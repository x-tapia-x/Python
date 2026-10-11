"""Tres programas independientes con la instrucción match-case."""

# 1. Patrón múltiple
x = 20
match x:
	case 10 | 20 | 30:
		print(f"Matched: {x}")
	case _:
		print("No match found")


# 2. Patrones de listas
data = ["a", "b", "c"]
match data:
	case [x, y]:
		print(f"Dos elementos: {x}, {y}")
	case [x, y, z]:
		print(f"Tres elementos: {x}, {y}, {z}")
	case _:
		print("Formato desconocido")


# 3. Patrón con guarda
x = 10
match x:
	case 10 if x % 2 == 0:
		print("10 es par")
	case 10:
		print("10 no es par")
	case _:
		print("No es 10")
