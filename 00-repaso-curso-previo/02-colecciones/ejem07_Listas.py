frutas = ["manzana", "banana", "naranja", "vainilla", "kiwi"]

print("Accediendo desde el inicio: ")
print(frutas[0])  # Imprime "manzana"
print(frutas[1])  # Imprime "banana"
print(frutas[2])  # Imprime "naranja"

print("\nAccediendo desde el final: ")
print(frutas[-1])  # Imprime "kiwi"
print(frutas[-2])  # Imprime "vainilla"
print(frutas[-3])  # Imprime "naranja"

frutas.append("pera")
print(frutas)  # Imprime ["manzana", "banana", "naranja", "vainilla", "kiwi", "pera"]

frutas.insert(1, "uva")
print(frutas)  # Imprime ["manzana", "uva", "banana", "naranja", "vainilla", "kiwi", "pera"]

frutas.remove("banana")
print(frutas)  # Imprime ["manzana", "uva", "naranja", "vainilla", "kiwi", "pera"]

fruta_eliminada = frutas.pop(2)
print(frutas)  # Imprime ["manzana", "uva", "vainilla", "kiwi", "pera"]
print(fruta_eliminada)  # Imprime "naranja"

frutas.reverse()
print(frutas)  # Imprime ["pera", "kiwi", "vainilla", "uva", "manzana"] (invertido)

frutas.sort()
print(frutas)  # Imprime ["kiwi", "pera", "uva", "vainilla", "manzana"] (orden alfabético)

frutas.reverse()
print(frutas)  # Imprime ["manzana", "vainilla", "uva", "pera", "kiwi"] (ordenado e invertido)