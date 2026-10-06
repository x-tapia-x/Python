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
print(f"{ROJO}R - Rojo{RESET}")
print(f"{AMARILLO}A - Amarillo{RESET}")
print(f"{AZUL}Z - Azul{RESET}")
print(f"{VERDE}V- Verde{RESET}")
print(f"{BLANCO}B - Blanco{RESET}")
print(f"{NEGRO}N - Negro{RESET}")
print(f"{FUCSIA}F - Fucsia{RESET}")

no_acertado = "-"
acertado_color = "?"

def colorAleatorio(fichas):
    ficha = random.choice(fichas)
    # print(f"Ficha: {ficha}")
    color = random.choice(ficha)
    ficha.remove(color)
    # print(f"Queda: {ficha}")
    # print(f"Color: {color}")
    return color

def letra_a_color(letra):
    color:str;
    match letra:
        case 'R':
            color = f"{ROJO}R{RESET}"
        case 'A':
            color = f"{AMARILLO}A{RESET}"
        case 'Z':
            color = f"{AZUL}Z{RESET}"
        case 'V':
            color = f"{VERDE}V{RESET}"
        case 'B':
            color = f"{BLANCO}B{RESET}"        
        case 'N':
            color = f"{NEGRO}N{RESET}"
        case 'F':
            color = f"{FUCSIA}F{RESET}"
    return color;

def validar_texto_intento(intento):
    if(len(intento)!=5):
        print("Longitud no valida")
        return False
    for letra in intento:
        if(letra not in ["R","A","Z","V","B","N","F"]):
            print(f"Letra {letra} no permitida")
            return False
    return True

fichas:list[list[str]] = [["R","A","Z","V","B","N","F"],["R","A","Z","V","B","N","F"]]

colores:str = []
ttl_colores:int = 5
for i in range(ttl_colores):
    colores.append(colorAleatorio(fichas))

# colores = ['R', 'Z', 'F', 'Z', 'N']
# print(f"Colores {colores}")

intentos:int = 6
ganado:bool = False;

while(intentos>0):
    intento:str=input(f"Intento Nº{intentos}: ")
    letras:str = ""
    
    resultado:str=""
    resultado2:str=""
    if(validar_texto_intento(intento)):
        colores_comprobar = colores.copy()
        cont_color=0
        for letra in intento:
            # ZAVNB
            color = colores_comprobar[cont_color]
            # print(letra + " -- "+color)
            if(letra == color):
                # print("Son iguales")
                resultado=resultado+letra_a_color(color)
                resultado2 = resultado2 + color
                pos = colores_comprobar.index(letra)
                colores_comprobar[pos]="*"
                # print(colores_comprobar)
            else:
                if(letra in colores_comprobar):
                    resultado=resultado+ acertado_color
                    resultado2 = resultado2 + acertado_color
                    pos = colores_comprobar.index(letra)
                    colores_comprobar[pos]="*"
                    # print("letra: "+letra)
                    # print(colores_comprobar)
                else:
                    resultado=resultado+  no_acertado  
                    resultado2 = resultado2 + no_acertado
            cont_color  = cont_color + 1
        # print("=============================")
        print(list(intento))
        print(list(resultado2))
        
        colores_str = "".join(colores)
        # print(intento +" --- "+colores_str)
        if(intento==colores_str):
            ganado=True
            break;
        intentos=intentos-1
    else:
        print("Por favor, introduce de nuevo")
        

if(ganado):
    print("Has ganado")
else:
    print("Lo siento, has perdido!")
            
    
    

    

