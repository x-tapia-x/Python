def s_gustos(gustos:list):
    cadena:str=""
    for g in gustos:
        cadena+=g+", "
    return cadena

persona_gustos:dict ={}

nombre:str=""
while(nombre!="*"):
    nombre = input("Nombre: ")
    if(nombre!="*"):
        gusto:str = input("Gusto: ")
        if(persona_gustos.get(nombre)):
            if(gusto in persona_gustos[nombre]):
                print(f"El gusto '{gusto}' ya existe")
            else:
                persona_gustos[nombre].append(gusto)
                print(f"Gusto '{gusto}' agregado a: '{nombre}'")
        else:
            persona_gustos[nombre]=[gusto]
            print(f"'{nombre}' agregado con su gusto '{gusto}'")
        
for persona, gustos in persona_gustos.items():
    string_gustos= s_gustos(gustos)
    print(f"Nombre: {persona}")
    print(f"Gustos: {string_gustos}")
print("-"*13,"FIN DEL PROGRAMA","-"*13)