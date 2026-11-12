facturas: dict = {
    "FAC260001": 123.20,
    "FAC260002": 203.23,
    "FAC260003": 450.00,
    "FAC260004": 89.95,
    "FAC260005": 310.50,
    "FAC260006": 67.80,
    "FAC260007": 1500.00,
    "FAC260008": 54.10,
    "FAC260009": 820.45,
    "FAC260010": 199.99,
    "FAC260011": 435.60,
    "FAC260012": 92.30,
}

opt: int = 0
num_fac: int
coste_fac: float
cobrado: float = 0
pendiente: float = 0

while opt != 4:
    print("=" * 10, "FACTURAS", "-" * 10)
    print("1) Añadir factura")
    print("2) Pagar factura")
    print("3) Listar Facturas")
    print("4) Terminar")
    opt = int(input("Opción elegida: "))

    match opt:
        case 1:
            print("Añadiendo factura")
            num_fac = input("Número de factura: ")
            coste_fac = float(input("Coste Factura: "))
            if num_fac in facturas:
                print("Factura ya existe")
            else:
                facturas[num_fac] = coste_fac
                pendiente = coste_fac
                print("Factura agregada con éxito")
        case 2:
            print("Pagando factura")
            num_fac = input("Número de factura: ")
            if(facturas.get(num_fac)):
                coste_fac = facturas.pop(num_fac)
                pendiente -= coste_fac
                cobrado += coste_fac
                print("Pendiente: ",pendiente)
                print("Cobrado: ",cobrado)
            else:
                print("No se ha encontrado la factura")
        case 3:
            print("Listando facturas")
            for f, c in facturas.items():
                # :<15 alinea la clave a la izquierda en un bloque de 15 caracteres
                # :8.2f alinea el float a la derecha ocupando 8 caracteres con 2 decimales
                print(f"Factura: {f:<15} {c:>8.2f} €")
            print("Pendiente: ",pendiente)
            print("Cobrado: ",cobrado)
        case 4:
            print("Saliendo")
        case _:
            print("Opción no válida")

print("="*10," FIN FACTURA","="*10)