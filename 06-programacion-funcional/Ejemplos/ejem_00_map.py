alumnos = [("Juan", 5), ("Ana", 7), ("Beatriz", 3)]
print(alumnos)

alumnos_mas_nota = list(map(lambda t: (t[0], t[1] + 1), alumnos))
# Es un ejemplo del uso de map(), es mejor usar:
# alumnos_mas_nota = [(t[0], t[1] + 1) for t in alumnos]

print(alumnos_mas_nota)