l_grande = [
    ("Fruta", "Manzana"),
    ("Verdura", "Zanahoria"),
    ("Fruta", "Plátano"),
    ("Lácteo", "Leche"),
    ("Carne", "Pollo"),
    ("Fruta", "Naranja"),
    ("Verdura", "Espinaca"),
    ("Panadería", "Pan integral"),
    ("Lácteo", "Yogur"),
    ("Fruta", "Fresa"),
    ("Carne", "Ternera"),
    ("Verdura", "Brócoli"),
    ("Fruta", "Uva"),
    ("Panadería", "Croissant"),
    ("Lácteo", "Queso"),
    ("Verdura", "Tomate"),
    ("Fruta", "Mango"),
    ("Carne", "Cerdo"),
    ("Panadería", "Baguette"),
    ("Lácteo", "Mantequilla")
]

l_enunciado = [("Nola", "don Pepito"), ("Nola", "don Jose"), ("Buenos", "días")]
l = l_grande


def diccionario_de_lista(l: list[tuple]) -> dict:
    d: dict = {}
    for clave, valor in l:
        if clave in d:
            d[clave].append(valor)
        else:
            d[clave] = [valor]  # <-- Se inicializa como lista
    return d


diccionadio: dict = diccionario_de_lista(l)
print(diccionadio)
for clave, valor in diccionadio.items():
    
    print("Clave: ", clave)
    print(valor)
    print("-------")
