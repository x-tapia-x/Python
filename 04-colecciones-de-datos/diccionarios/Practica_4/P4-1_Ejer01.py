def normalizar_texto(cadena: str):
    cadena2: str = ""
    
    for c in cadena:
        c = c.lower()
        cadena2 += sin_tildes(c)
    return cadena2

def sin_tildes(letra:str):
    tildes = {'á':'a','é':'e','í':'i','ó':'o','ú':'u'}
    if(tildes.get(letra)):
        return tildes[letra]
    return letra


cadena = "Qué lindo día que hace hoy"
new_cadena = normalizar_texto(cadena)
lista = new_cadena.split(" ")
palabras:dict = {}
print(lista)

for pal in lista:
    if(palabras.get(pal)):
        palabras[pal]+=1
    else:
        palabras[pal]=1
        
print(palabras)
        
