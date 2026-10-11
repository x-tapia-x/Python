def primera_letra(cadena):
    lista = cadena.split(" ");
    nueva = ""
    for l in lista:
        nueva = nueva + l[:1]
    return nueva

def primera_mayuscula(cadena):
    lista = cadena.split(" ");
    nueva = ""
    for l in lista:
        nueva = nueva + l[:1].upper() + l[1:] + " "
    return nueva

def cominzan_por_a(cadena):
    lista = cadena.split(" ");
    nueva = ""
    for l in lista:
        if(l.upper().startswith("A")):
            nueva = nueva + l + " "
    return nueva
        
cadenas= ["Universal Serial Bus", "república argentina", "Antes de Ayer"]

for c in cadenas:
    print(f"============ CADENA: {c} ============")
    nueva_cadena = primera_letra(c)
    print(f"Iniciales: {nueva_cadena}")
    nueva_cadena = primera_mayuscula(c)
    print(f"Primera Mayuscula: {nueva_cadena}")
    nueva_cadena = cominzan_por_a(c)
    print(f"Primera Mayuscula: {nueva_cadena}")
