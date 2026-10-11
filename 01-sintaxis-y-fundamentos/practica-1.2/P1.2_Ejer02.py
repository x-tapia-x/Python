producto = input("Producto: ")
cantidadComprada = int(input("Cantidad Comprada: "))
precioUnitario = float(input("Precio Unitario: "))

subTotal = cantidadComprada * precioUnitario
total = subTotal + (subTotal * 0.21)

# Imprimir el ticket formateado
print("\n" + "=" * 32)
print("         TICKET DE COMPRA       ")
print("=" * 32)
print(f"{'Producto':<15} {'Cant':^5} {'Total':>8}")
print("-" * 32)

# Formateo del producto (<15), cantidad (^5) y total (8.2f)
print(f"{producto:<15} {cantidadComprada:^5} {total:8.2f}€")
print("=" * 32)


# :<15: Texto alineado a la izquierda ocupando 15 espacios.
# :^5: Valor centrado en 5 espacios.
# :8.2f: Número alineado a la derecha en 8 espacios totales con 2 decimales.