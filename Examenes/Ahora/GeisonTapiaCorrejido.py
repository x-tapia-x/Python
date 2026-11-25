# ==============================================================================
# 1. DATOS DE PARTIDA
# ==============================================================================
categorias_lista = [
    "Portátiles",
    "Periféricos",
    "Monitores",
    "Almacenamiento",
    "Periféricos",
    "Monitores",
]

ids_lista = ["P01", "P02", "P03", "P04", "P05"]

datos_lista = [
    ["Teclado Mecánico", "Periféricos", "60.0", "15"],
    ['Monitor 4K 27"', "Monitores", "300.0", "5"],
    ["Ratón Inalámbrico", "Periféricos", "25.0", "0"],
    ["Disco SSD 1TB", "Almacenamiento", "80.0", "20"],
    ["Laptop Gaming", "Portátiles", "1200.0", "3"],
]

ventas = [
    ("P01", 2, 10),  # Vendidas 2 unidades de P01 con 10% de descuento
    ("P05", 1, 5),
    ("P01", 1, 0),
    ("P04", 5, 15),
    ("P01", 6, 0),
    ("P03", 2, 0),  # Intento de venta sin stock
    ("P06", 3, 5),  # Intento de venta de un producto descatalogado
]


# ==============================================================================
# 2. FUNCIONES A IMPLEMENTAR
# ==============================================================================
"""
   A.Convierte las listas iniciales en un conjunto de categorías y un diccionario
    realizando el casting de tipos.
    """


def preparar_estructuras(
    categorias_lista: list, ids_lista: list, datos_lista: list
) -> tuple:
    categorias_set: set = set(categorias_lista)
    catalogo_dict: dict = {}
    for id, dato in zip(ids_lista, datos_lista):
        nombre: str
        categoria: str
        precio: float
        stock: int
        nombre, categoria, precio, stock = dato
        precio = float(precio)
        stock = int(stock)
        catalogo_dict[id] = {
            "nombre": nombre,
            "categoria": categoria,
            "precio": precio,
            "stock": stock,
        }
    return categorias_set, catalogo_dict


"""
   B.1 Devuelve un conjunto con las categorías únicas que tienen al menos una venta efectiva.
    """


def get_categorias_vendidas(ventas_list: list, catalogo_dict: dict) -> set:
    ventas_efectivas: set = set()
    for venta in ventas_list:
        id_producto: str = venta[0]
        unidades: int = int(venta[1])
        if id_producto in catalogo_dict:
            p = catalogo_dict[id_producto]
            if p["stock"] - unidades >= 0:
                ventas_efectivas.add(p["categoria"])
    return ventas_efectivas


"""
   B.2 Procesa cada venta, actualiza el stock en el catálogo original y devuelve
    una tupla con (total_recaudado, lista_de_ids_agotados).
    """


def procesar_ventas_y_actualizar_stock(ventas_list: list, catalogo_dict: dict) -> tuple:
    importe_total: float = 0
    ids_agotados: list = []
    for venta in ventas_list:
        # print(venta)
        id_producto: str
        unidades: int
        descuento: int
        id_producto, unidades, descuento = venta
        if id_producto in catalogo_dict:
            p = catalogo_dict[id_producto]
            stock_para_mostrar: int = p["stock"]
            if p["stock"] - unidades >= 0:
                p["stock"] -= unidades
                importe = unidades * p["precio"]
                if descuento > 0:
                    importe -= importe * (descuento / 100)
                importe_total += importe
                nombre = p["nombre"]
                print(
                    f"[OK] Venta procesada: {unidades}x {nombre} ({id_producto}) -> {importe} €"
                )
            else:
                print(
                    f"[ERROR] Stock insuficiente para Ratón Inalámbrico ({id_producto}). Solicitado: {unidades}, Disponible: {stock_para_mostrar}"
                )
            if p["stock"] == 0:
                ids_agotados.append(id_producto)
        else:
            print(f"[AVISO] El producto {id_producto} no existe en el catálogo")
    return importe_total, ids_agotados


"""
    B.3 Calcula el valor monetario total del stock restante agrupado por categoría.
    """


def generar_resumen_por_categoria(catalogo_dict: dict) -> dict:
    resumen_por_categoria = {}

    for p_data in catalogo_dict.values():
        categoria = p_data["categoria"]

        
        if categoria not in resumen_por_categoria:
            resumen_por_categoria[categoria] = 0.0

        resumen_por_categoria[categoria] += (
            p_data["precio"] * p_data["stock"]
        )

    return resumen_por_categoria



# ==============================================================================
# 3. PROGRAMA PRINCIPAL
# ==============================================================================

# 1. Preparar estructuras iniciales
categorias_set: set
catalogo_dict: dict
categorias_set, catalogo_dict = preparar_estructuras(
    categorias_lista, ids_lista, datos_lista
)
print("CATEGORÍAS")
print(categorias_set)
print()
print("CATÁLOGO")
for p, data in catalogo_dict.items():
    print(p, data)

# 2. Obtener categorías con ventas efectivas
ventas_efec: set
ventas_efec = get_categorias_vendidas(ventas, catalogo_dict)
print("\nCategorías con ventas efectivas: ", ventas_efec)

# 3. Procesar ventas y actualizar inventario
print("\nPROCESANDO VENTAS")
imp_total: float
ids_agot: float
imp_total, ids_agot = procesar_ventas_y_actualizar_stock(ventas, catalogo_dict)
print("\nRESULTADOS DE FACTURACIÓN")
print("Importe total recaudado: ", imp_total, "€")
if ids_agot == []:
    print("No hay productos agotados")
else:
    print("Productos agotados (stock = 0): ", ids_agot)

# 4. Resumen de inventario por categoría
resumen: dict
resumen = generar_resumen_por_categoria(catalogo_dict)
print("VALOR DEL INVENTARIO RESTANTE POR CATEGORA")
for c, valor in resumen.items():
    print(f" - {c}: ", valor, "€")
