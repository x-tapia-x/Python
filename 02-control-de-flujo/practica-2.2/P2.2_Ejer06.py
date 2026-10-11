"""Ejemplos de interrupción del flujo en bucles."""

# El bloque else solo se ejecuta si el for termina normalmente.
print("Bucle for con break y else:")
for numero in range(1, 6):
	print(f"  Comprobando {numero}")
	if numero == 3:
		print("  Se cumple la condición: se ejecuta break")
		break
else:
	print("  El bucle terminó normalmente; se ejecuta el else")

print("El bloque else no se ejecuta porque el bucle terminó con break.\n")

# continue omite el resto de la iteración actual y pasa a la siguiente.
print("Bucle for con continue:")
for numero in range(1, 6):
	if numero % 2 == 0:
		print(f"  {numero} es par: se ejecuta continue")
		continue

	print(f"  {numero} es impar: se ejecutan las instrucciones restantes")
