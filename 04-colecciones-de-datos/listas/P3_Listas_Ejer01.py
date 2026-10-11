num: int = 0
listaNums = []

while num >= 0:
    num: int = int(input("Escribe un número: "))
    if num < 0:
        print("Es número negativo")
    else:
        listaNums.append(num)


print(f"Lista: {listaNums}")
numMax = max(listaNums)
print(f"Máximo de la lista: {numMax}")
pares = []
for num in listaNums:
    if num % 2 == 0:
        pares.append(num)

print(f"Pares: {pares}")
