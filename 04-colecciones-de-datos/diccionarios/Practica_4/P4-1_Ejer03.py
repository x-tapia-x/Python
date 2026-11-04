from dic_codigoMorse import CODIGO


def codigo_morse(cod):
    for letra, code in CODIGO.items():
        if(code == cod):
            return letra 
    return " "
        
cad_py = ".--. -.-- - .... --- -."
cad_sos = "... --- ..."
cadena_codigos:str = cad_py
codigos:str = cadena_codigos.split(" ")
cod:str=""
cadena:str = ""
for cod in codigos:
    cadena += codigo_morse(cod)
print(cadena)
    