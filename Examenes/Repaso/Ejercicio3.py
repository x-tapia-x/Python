def anyadir_precio(inmueble: dict):
    zona: str = inmueble["zona"]
    precio = (
        (
            inmueble["metros"] * 1000
            + inmueble["habitaciones"] * 5000
            + inmueble["garaje"] * 15000
        )
        * inmueble["año"]
        / 100
    )
    if zona == "B":
        precio = precio * 1.5
    inmueble["precio"] = precio


def buscar(inmuebles: list[dict], precio: float) -> list[dict]:
    nuevos: list[dict] = []
    for i in inmuebles:
        if (i["precio"] <= precio):
            nuevos.append(i)
    return nuevos


inmuebles: list = [
    {"año": 2000, "metros": 100, "habitaciones": 3, "garaje": True, "zona": "A"},
    {"año": 2012, "metros": 60, "habitaciones": 2, "garaje": True, "zona": "B"},
    {"año": 1980, "metros": 120, "habitaciones": 4, "garaje": False, "zona": "A"},
    {"año": 2005, "metros": 75, "habitaciones": 3, "garaje": True, "zona": "B"},
    {"año": 2015, "metros": 90, "habitaciones": 2, "garaje": False, "zona": "A"},
]

print(inmuebles)
for uno in inmuebles:
    anyadir_precio(uno)

for inmueble in inmuebles:
    print(inmueble)

precio: float = float(input("Escribe un precio: "))
inmueblesPorPrecio = buscar(inmuebles, precio)
for i in inmueblesPorPrecio:
    print(i)
