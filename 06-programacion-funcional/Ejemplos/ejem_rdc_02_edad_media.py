from functools import reduce

personas = [
    {"Nombre": "Alicia", "Edad": 22, "Sexo": "F"},
    {"Nombre": "Bob", "Edad": 25, "Sexo": "M"},
    {"Nombre": "Charlie", "Edad": 33, "Sexo": "M"},
    {"Nombre": "Diana", "Edad": 15, "Sexo": "F"},
    {"Nombre": "Esteban", "Edad": 30, "Sexo": "M"},
    {"Nombre": "Federico", "Edad": 44, "Sexo": "M"},
]

def filtrar_por_sexo(personas, sexo):
    return list(filter(lambda d: d["Sexo"] == sexo, personas))    

mujeres=filtrar_por_sexo(personas, "F")
hombres=filtrar_por_sexo(personas, "M")
print(mujeres)
print(hombres)
media_mujeres = reduce(lambda suma, d: suma + d["Edad"], mujeres, 0) / len(mujeres)
print(media_mujeres)

media_hombres = reduce(lambda suma, d: suma + d["Edad"], hombres, 0) / len(hombres)
print(media_hombres)