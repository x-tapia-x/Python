nombre = ""
lista_nombres = []
"""
while(nombre!="-1"):
    nombre = input("Nombre: ")
    lista_nombres.append(nombre)
"""
lista_nombres = ["Geison","Alexander", "Tapia","Carrera", "Geison", "Alexander","Tapia", "Geison","Tapia"] 
unicos = []
for nombre in lista_nombres:
    está = False;
    for n in unicos:
        if(nombre == n[0]):
            está = True
            break;
    if not está:
        unico=[nombre, lista_nombres.count(nombre)]
        unicos.append(unico)
        
print(f"Unicos: {unicos}")

for u in unicos:
    print(f"{u[0]}: {u[1]}")