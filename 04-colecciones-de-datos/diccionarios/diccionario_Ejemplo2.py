d1 = {"a": 1, "b": 2, "c": 3}
d2 = {"d": 4, "a": 1.5, "e": 5, "c": 3.5}

claves_comunes = d1.keys() & d2.keys()
print(claves_comunes)

claves_union = d1.keys() | d2.keys()
print(claves_union)
print(d1.keys() ^ d2.keys())  # Las que no se repiten, están en ambos pero no se repiten

bal = {
    23: "Jordan",
    "nombre": "Michael",
    "equipo": "Chicago",
    "anillos": {"temporadas": [91, 92, 93, 96, 97, 98]},
}
print(bal["anillos"])
print(bal["anillos"]["temporadas"])
print(bal["anillos"]["temporadas"][2])