data: str = "nif;nombre;email;teléfono;descuento\n01234567;Luis González;luisgonzalez@mail.com;656343576;12.5\n71476342J;MacarenaRamírez;macarena@mail.com;692839321;8\n63823376M;Juan José Martínez;juanjo@mail.com;664888233;5.2\n98376547F;Carmen Sánchez;carmen@mail.com;667677855;15.7"
lineas: list = data.split("\n")
encabezados: list = lineas.pop(0).split(";")
encabezados.pop(0)
print(encabezados)
clientes: dict = {}
print(lineas)
for l in lineas:
    datos: list = l.split(";")
    dni: str = datos.pop(0)
    print(l)
    print(datos)
    print(dni)
    clientes[dni] = {}
    for dato, encabezado in zip(datos, encabezados):
        print(encabezado)
        print(dato)
        clientes[dni][encabezado] = dato
for dni, datos in clientes.items():
    print("Cliente: " + dni)
    print(datos)
