alumnos = [("Juan", 5), ("Ana", 7), ("Beatriz", 3)]
print(alumnos)

aprobados = list(filter(lambda t: t[1] >= 5, alumnos))
print(aprobados)
