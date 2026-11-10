import random

p1 = input("Nombre 1er Personaje: ")
p2 = input("Nombre 2do Personaje: ")


ataque1 = random.randint(1, 11)
print(f"Ataque 1: {ataque1}")
ataque2 = random.randint(1, 11)
print(f"Ataque 2: {ataque2}")


defensa1 = random.randint(1, 16)
print(f"Defensa 1: {defensa1}")
defensa2 = random.randint(1, 16)
print(f"Defensa 2: {defensa2}")

jugadores = [[p1, ataque1, defensa1], [p2, ataque2, defensa2]]
print(f"Info jugadores: {jugadores}")
