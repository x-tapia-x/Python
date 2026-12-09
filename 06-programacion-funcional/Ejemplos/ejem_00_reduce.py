from functools import reduce

alumnos = [("Juan", 5), ("Ana", 7), ("Beatriz", 3)]
print(alumnos)

# suma = 0
# for a in alumnos:
#     suma = suma + a[1]
# media = suma / len(alumnos)
# print(media)

media = reduce(lambda acumulador, t: acumulador + t[1], alumnos, 0) / len(alumnos)
print(media)
