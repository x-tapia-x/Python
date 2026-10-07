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
        case _:
            color = letra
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

def eliminar_color(letra, colores):
    pos = colores.index(letra)
    colores[pos]="*"

def validar_posicion(intento, colores, resultado):
    
    for letra, color, cont in zip(intento, colores, range(0,5)):
        # rint(f"Letra: {letra} - Color: {color} - Contador {cont}")
        if(letra == color):
            resultado[cont]=color
            eliminar_color(letra, colores)
        else:
            resultado[cont]="-"
    return resultado
            
def validar_color(intento, colores, resultado):
    # RFZVN
    for i in range(0,5):
        letra = intento[i]
        # print(letra)
        if(resultado[i]=="-"):
            # print(f"Letra {i}: {letra}")
            # print(f"Validando color... en {colores}")
            if(letra in colores):
                # print(f"{letra} esta en {colores}")
                # print(f"Colores quedan {colores}")
                eliminar_color(letra, colores)
                resultado[i]="?"
    return resultado
            
            
fichas:list[list[str]] = [["R","A","Z","V","B","N","F"],["R","A","Z","V","B","N","F"]]

colores:str = []
ttl_colores:int = 5
for i in range(ttl_colores):
    colores.append(colorAleatorio(fichas))


intentos:int = 6
intentosUsados:int = 0
ganado:bool = False;



while(intentosUsados<intentos):
    intento:str=input(f"\nIntento Nº{intentosUsados+1}: ")
    letras:str = ""
    
    resultado = ['','','','','']
    if(validar_texto_intento(intento)):
        intentosUsados=intentosUsados+1
        colores_comprobar = colores.copy()
        
        resultado = validar_posicion(intento, colores_comprobar, resultado);
        # print(f"Validado Posicion: {resultado}")
        resultado = validar_color(intento, colores_comprobar, resultado);
        # print(f"Validado Color: {resultado}")
        
        print(intento)
        resultado_con_color:str = ""
        for c in resultado:
            resultado_con_color=resultado_con_color+letra_a_color(c)
            
        print(resultado_con_color)
        
        if(list(intento)==colores):
            ganado=True
            break;        
    else:
        print("Por favor, introduce de nuevo")
        

if(ganado):
    print("Has ganado")
else:
    print("Lo siento, has perdido!")
    print(f"La combinación era: {colores}")
            
    
    

    

