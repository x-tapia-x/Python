def cadena_subcadena(c1, c2):
    return c2 in c1

def anterior_alfabeticamente(c1, c2):
    lista = [c1,c2];
    lista.sort();
    return lista[0]

cadenas= [["subcadena", "cadena"], ["kde","gnome"]]

for c in cadenas:
    cadena1 = c[0]
    cadena2 = c[1]
    esSubcadena = cadena_subcadena(cadena1,cadena2)
    if(esSubcadena):
        print(f"Cadena: {cadena1} Contiene {cadena2}")
    else:
        print(f"Cadena: {cadena1} NO contiene {cadena2}")
    
    anterior = anterior_alfabeticamente(cadena1,cadena2)
    print(f"Entre {cadena1} y {cadena2} está primero {anterior}")