from dic_codigoMorse import CODIGO


def codigo_morse(l):
    if(CODIGO.get(l)):
        return CODIGO[l]
    return " "

palabra:str = "SOS"
cod:str=""
for l in palabra:
    cod += codigo_morse(l) + " "
    
cod = cod[:-1]
print(cod)
