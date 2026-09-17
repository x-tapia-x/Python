caramelos:int = int(input("Caramelos: "))
asistentes:int = int(input("Asistentes: "))

caramelos_Por_Asistente, resto_Caramelos= divmod(caramelos, asistentes)

print(f"Caramelos por persona: {caramelos_Por_Asistente}")
print(f"Sobran: {resto_Caramelos}")