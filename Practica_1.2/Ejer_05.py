a = 256
b = 256
x = [1, 2]
y = [1, 2]

print(f"a == b: {a == b}")
print(f"a is b: {a is b}")
print(f"id a: {id(a)}")
print(f"id b: {id(b)}")

# EXPLICACIÓN DEL COMPORTAMIENTO:
#
# 1. En enteros (a e b):
#    CPython reutiliza en memoria los enteros pequeños (de -5 a 256) mediante un mecanismo
#    llamado "Integer Caching". Como 256 está en este rango, 'a' y 'b' apuntan exactamente
#    a la misma dirección de memoria. Por eso 'a is b' es True.

print(f"\nx == y: {x == y}")
print(f"x is y: {x is y}")
print(f"id x: {id(x)}")
print(f"id y: {id(y)}")

# 2. En listas (x e y):
#    Las listas son objetos mutables. Cada vez que declaras [1, 2], Python se ve obligado
#    a reservar un bloque de memoria totalmente nuevo e independiente para que puedas
#    modificar una lista sin alterar la otra. Por eso tienen IDs diferentes y 'x is y' es False.