datos = ["DAW", 10, 20.5, ["Python", "Java", "C++"], True, "Salesianas"]
# Responde qué devuelve cada expresión:
p1 = datos[1:4] # 10, 20.5, ['Python', 'Java', 'C++']
p2 = datos[3][1] # Java
p3 = datos[-2:] # True, Salesianas
p4 = datos[::2] # Sala de dos en dos, DAW, 20.5, Salesianas
datos[3].append("SQL")
p5 = datos[3] # ['Python', 'Java', 'C++', 'SQL']

print(p1)
print(p2)
print(p3)
print(p4)
print(p5)

datos.append(["HTML", "CSS"]) # Agrega toda la lisla como nuevo
print(datos)
datos.extend(["HTML", "CSS"]) # Agrega cada elemento de la lista como elemento de datos
print(datos)