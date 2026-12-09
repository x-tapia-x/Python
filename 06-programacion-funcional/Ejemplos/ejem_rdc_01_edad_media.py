from functools import reduce

personas = [
    {"Nombre": "Alicia", "Edad": 22},
    {"Nombre": "Bob", "Edad": 29},
    {"Nombre": "Charlie", "Edad": 33},
]

media = reduce(lambda acum, p: acum + p["Edad"], personas, 0) / len(personas)
print(media)
