"""
def mostrar_pantalla(texto, simbolo="-", tam_total=30):
    tam_texto:int=texto.length()
    print(tam_texto)

"""

diccionario_hecho = {
    "El": "The",
    "el": "the",
    "perro": "dog",
    "gato": "cat",
    "corre": "runs",
    "duerme": "sleeps",
    "rápido": "fast",
    "en": "in",
    "parque": "park",
    "jardín": "garden",
    "y": "and",
    "muy": "very",
}

yes = ("s", "si", "sí")

print("-"*13,"DICCIONARIO ESPAÑOL - INGLES","-"*13)
esp_ing:dict = diccionario_hecho

palabra=""
while(palabra!="*"):
    palabra = input("Palabra en español: ")
    if(palabra!="*"):
        if(esp_ing.get(palabra)):
            print("Esa palabra ya existe y su traduccion es: "+esp_ing.get(palabra))
            modificar:str = input("Quieres modificar la traduccion?: ")
            if(modificar in yes):
                traduccion = input("Nueva traducción: ")    
                esp_ing[palabra] = traduccion
        else:
            traduccion = input("Traducción: ")
            esp_ing[palabra] = traduccion

print(esp_ing)

print("-"*13,"TRADUCIR FRASE","-"*13)
frase:str = input("Frase: ")
lista_frase = frase.split(" ")

frase_ing=""
for pal in lista_frase:
    if(esp_ing.get(pal)):
        frase_ing+=esp_ing.get(pal)+" "
    else:
        frase_ing+=pal+" "
        
print(frase_ing)
print("-"*13,"FIN DEL PROGRAMA","-"*13)