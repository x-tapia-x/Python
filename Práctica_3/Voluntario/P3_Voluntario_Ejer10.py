import random

# Códigos de color ANSI
RESET   = "\033[0m"
ROJO    = "\033[31m"
AMARILLO= "\033[33m"
AZUL    = "\033[34m"
VERDE   = "\033[32m"
BLANCO  = "\033[37m"
NEGRO   = "\033[30m"
FUCSIA  = "\033[35m"  # También conocido como Magenta

# Ejemplos de impresión
print(f"{ROJO}Rojo{RESET}")
print(f"{AMARILLO}Amarillo{RESET}")
print(f"{AZUL}Azul{RESET}")
print(f"{VERDE}Verde{RESET}")
print(f"{BLANCO}Blanco{RESET}")
print(f"{NEGRO}Negro{RESET}")
print(f"{FUCSIA}Fucsia{RESET}")

def colorAleatorio(fichas):
    ficha = random.choice(fichas)
    print(f"Ficha: {ficha}")
    color = random.choice(ficha)
    ficha.remove(color)
    print(f"Queda: {ficha}")
    print(f"Color: {color}")
    return color

def letra_a_color(letra):
    color:str;
    match letra:
        case 'R':
            color = "rojo"
        case 'A':
            color = "Amarillo"

fichas:list[list[str]] = [["rojo","amarillo","azul","verde","blanco","negro","fucsia"],["rojo","amarillo","azul","verde","blanco","negro","fucsia"]]

colores:str = []
ttl_colores:int = 5
for i in range(ttl_colores):
    colores.append(colorAleatorio(fichas))
    print(f"{i}")    

print(f"Colores {colores}")

intentos:int = 6
while(intentos>0):
    intentos=intentos-1
    intento:str=input(f"Intento Nº{intentos}: ")
    

