punto = (3, 4)

print(punto[0])  # Imprime 3

print(punto[1])  # Imprime 4

print("\nEjemplo Tupla: ")
mi_tupla = (1, 2, 3, 2, 4, 2)
print(mi_tupla)
print ("Veces que aparece 2: ",mi_tupla.count(2))
print("Tamaño de la Tupla: ",len(mi_tupla))

print (mi_tupla.index(2))   # Salida: 1

print (mi_tupla.index(2, 2))   #Salida: 3

print (mi_tupla.index(2, 2, 4))   #Salida: 3
