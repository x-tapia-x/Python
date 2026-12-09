alumnos = [("Juan",5),("Ana",7),("Beatriz",3)]
print(alumnos)
alumnos.sort(key=lambda t: t[1], reverse=True)
print(alumnos)
