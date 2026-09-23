nombre:str="rosa"
# nombre[0]='R'
# print(nombre)

lista=['r','o','s','a']
lista[0]='R'
print(lista)

l=[]

l1=list()

# no se pueden crear listas vacias

listaNombre = list(nombre)
listaNombre[0] = 'R'
nombre = "".join(listaNombre)
print(listaNombre)
print(nombre)


print(len(listaNombre))

if 'a' in listaNombre:
    print(f"'a' está en la lista {listaNombre}")