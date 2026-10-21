# Lista de videojuegos favoritos del Grupo A
juegos_grupo_a: list[str] = [
    "Elden Ring",
    "Minecraft",
    "Valorant",
    "The Witcher 3",
    "League of Legends",
    "Grand Theft Auto V",
    "Hollow Knight",
    "Rocket League",
    "Red Dead Redemption 2",
    "Overwatch 2"
]

# Lista de videojuegos favoritos del Grupo B
juegos_grupo_b: list[str] = [
    "Minecraft",                  # Coincide con Grupo A
    "Fortnite",
    "Elden Ring",                 # Coincide con Grupo A
    "FIFA 24 / EA FC 24",
    "The Legend of Zelda: TOTK",
    "Grand Theft Auto V",         # Coincide con Grupo A
    "Cyberpunk 2077",
    "Red Dead Redemption 2",      # Coincide con Grupo A
    "Apex Legends",
    "Super Smash Bros. Ultimate"
]

juegos_grupo_a = set(juegos_grupo_a)
juegos_grupo_b = set(juegos_grupo_b)

# Comprobaciones
print(f"Juegos del Grupo A: {len(juegos_grupo_a)}")
print(f"Juegos del Grupo B: {len(juegos_grupo_b)}")

juegos_gustan_a_todos = juegos_grupo_a & juegos_grupo_b
juegos_gustan = juegos_grupo_a | juegos_grupo_b
juegos_que_les_gustan_solo_a_a =juegos_grupo_a - juegos_grupo_b

print()
print("Les gusta a todos")
print(juegos_gustan_a_todos)
print()
print("Juegos unicos")
print(juegos_gustan)
print()
print("Juegos que les gusta solo a A")
print(juegos_que_les_gustan_solo_a_a)