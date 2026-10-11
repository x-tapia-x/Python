def esAnagrama(c1, c2):
    c1 = c1.upper()
    c2 = c2.upper()
    if len(c1) != len(c2):
        # print("Palabras no tienen el mismo tamaño")
        return False
    unicos1 = set(c1)
    unicos2 = set(c2)
    # print(f"u1 {unicos1}")
    # print(f"u2 {unicos2}")
    if len(unicos1) != len(unicos2):
        # print("Listas no tienen el mismo tamaño")
        return False
    
    for u1, u2 in zip(unicos1, unicos2):
        if(u1 not in unicos2):
            # print(f"{u1} no está en {unicos2}")
            return False;
        if(u2 not in unicos1):
            # print(f"{u2} no está en {unicos1}")
            return False;
    return True;


par_cadenas = [
    ["Amor", "Roma"],
    ["Caso", "Saco"],
    ["Vela", "Abel"],
    ["Sergio", "Riesgo"],
]
for c in par_cadenas:
    c1 = c[0]
    c2 = c[1]
    anagrama = esAnagrama(c1, c2)
    if anagrama:
        print(f"La palabra {c1} es anagrama con {c2}")
    else:
        print(f"La palabra {c1} NO es anagrama con {c2}")
