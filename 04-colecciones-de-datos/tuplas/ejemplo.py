"""
lista = [2,4,5]
lista[2]=lista[2]+1
print(lista)

tupla = (2,4,5)
# tupla[2]=7
print(tupla)

tupla=("Lunes", "Martes", "Miércoles")

for d in tupla:
    print(d)

if("Lunes" in tupla):
    print("Está")
    
def retornar_tupla():
    return ("Rosa","DAW","Infomática") # por defecto si no ponemos los paretenecis lo convierte en una tupla y eso es lo que en realidad retorna


nombre, ciclo, especialidad, = retornar_tupla()

"""
lista = ["Ana","Pepe","Ana","Bea"]
lista_sin_repes=set(lista)
print(lista_sin_repes)

conjunto = {1,2,3,2,2,4,3,5}
# c={} crea un dicionario
print(conjunto)

conjunto.add(4)
if(conjunto.add(0)):
    print("Agregado")


print(conjunto)

conjunto.update([1,4,7,9,5])
print(conjunto)

primero = conjunto.pop()
print(primero)
segundo = conjunto.pop()
print(segundo)
print(conjunto)


A = {1,2,3,4}
B = {3,4,5}
print(A-B)