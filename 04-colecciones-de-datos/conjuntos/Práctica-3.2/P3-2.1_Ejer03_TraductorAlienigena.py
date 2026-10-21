palabras: list[str] = [
    "sol", "casa", "código", "python", "luz", "zorg",
    "música", "casa", "perro", "sol", "datos",
    "gato", "código", "mar", "luz", "árbol",
    "python", "nube", "sol", "libro", "casa","zorg",
    "viento", "código", "flor", "perro", "luz","zorg",
    "teclado", "mar", "datos", "sol", "nube",
    "pantalla", "casa", "python", "gato", "luz",
    "música", "código", "árbol", "mar", "sol"
]

# -------------------------------------------------------------------
# a. Qué palabras dijeron los alienígenas (palabras únicas)
# -------------------------------------------------------------------
# Al convertir a set(), eliminamos automáticamente los duplicados
palabras_unicas = set(palabras)

print("a. Palabras únicas dichas por los alienígenas:")
for pal in palabras_unicas:
    print(" - "+pal)

# -------------------------------------------------------------------
# b. Convierte ese conjunto en una tupla ordenada alfabéticamente
# -------------------------------------------------------------------
# sorted() toma el conjunto, lo ordena alfabéticamente y devuelve una lista.
# Luego usamos tuple() para convertir esa lista en una tupla.
tupla_ordenada = tuple(sorted(palabras_unicas))

print("\nb. Tupla de palabras ordenadas alfabéticamente:")
for pal in tupla_ordenada:
    print(" - "+pal)

# -------------------------------------------------------------------
# c. Cuenta cuántas veces se repite la palabra "zorg" en la lista original
# -------------------------------------------------------------------
# Usamos el método .count() directamente sobre la LISTA original
veces_zorg = palabras.count("zorg")

print(f"\nc. La palabra 'zorg' se repite {veces_zorg} veces en la lista original.")