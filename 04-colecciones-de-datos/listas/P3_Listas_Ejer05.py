def filtrar_palabras(lista, n):
    palabras_filtradas = []
    for pal in lista:
        if (len(pal)>n):
            palabras_filtradas.append(pal)
    return palabras_filtradas

lista = ["Hola mundo","Elefante", "DAW 2", "Salesianas"]
num = 7

palabras = filtrar_palabras(lista, num);
print(f"Palabras filtradas: {palabras}")