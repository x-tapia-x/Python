num = int(input("Número: "))
numBin = bin(num)
numOct = oct(num)
numHex = hex(num)

# Imprime con prefijos
print("\n" + "=" * 40)
print(f"=             CONVERCIONES             =")
print("=" * 40)
print(f"SIN FORMATEAR")
print(f"{'Número Binario':<30} {numBin}")
print(f"{'Número Octal':<30} {numOct}")
print(f"{'Número Hexadecimal':<30} {numHex}")

print(f"\n" + "FORMATEADO(SIN USAR FUNCIONES)")
# Imprime directamente sin prefijos (ejemplo para 10: 1010, 12, a)
print(f"{'Número Binario':<30} {num:b}")
print(f"{'Número Octal':<30} {num:o}")
print(f"{'Número Hexadecimal':<30} {num:x}")  # Usa :X si lo quieres en mayúsculas

print(f"\n" + "FORMATEADO(SLICING)")
# Eliminar los dos primeros caracteres mediante slicing:
numBin = bin(num)[2:]
numOct = oct(num)[2:]
numHex = hex(num)[2:]

print(f"{'Número Binario':<30} {numBin}")
print(f"{'Número Octal':<30} {numOct}")
print(f"{'Número Hexadecimal':<30} {numHex}")