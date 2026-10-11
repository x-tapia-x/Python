textoProductos=input("Productos: ")
productos=textoProductos.upper().split(",")
producto = "LECHE"
if(producto in productos):
    print(f"{producto} está en la lista")

print(productos)
print(f"Hay {len(productos)} productos")
if(all(productos)):
    print("TODOS están llenos")
else:
    print("ALguno está vacio")
    


    