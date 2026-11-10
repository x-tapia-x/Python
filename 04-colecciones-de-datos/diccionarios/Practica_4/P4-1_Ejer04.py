agenda: dict = {}
agenda: dict = {
    "Geison": 623333011,
    "Gio": 600600600,
    "Alicia": 6565656,
    "Aaron": 644443333
}

opt: int = 0
yes = ("s", "si", "sí")
while opt != 5:
    print("=" * 15, "AGENDA", "=" * 15)
    print("1) Añadir/Modificar")
    print("2) Buscar")
    print("3) Borrar")
    print("4) Listar")
    print("5) Salir")
    opt = int(input("Opción: "))
    match opt:
        case 1:
            nombre = input("Nombre: ")
            tel = agenda.get(nombre)
            if tel:
                print("Tel:", tel)
                modificar:str = input("¿Deseas modificar el teléfono? (s/n): ").strip().lower()
                if modificar in yes:
                    new_tel = input("Telefono nuevo: ")
                    agenda[nombre] = new_tel
                    print("Modificado con exito")
                else:
                    print("No se ha modificado el telefono")
            else:
                tel = input("Telefono: ")
                agenda[nombre] = tel
                print("Añadido con exito")
        case 2:
            cadena: str = input("Cadena para buscar: ")
            cont: int = 0
            for contacto, tel in agenda.items():
                if contacto.startswith(cadena):
                    print(contacto + ": " + str(tel))
                    cont += 1
            if cont == 0:
                print("No se han encontrado contactos con esa cadena")
        case 3:
            nombre = input("Nombre: ")
            if agenda.get(nombre):
                borrar:str = input("Deseas eliminarlo de la agenda? (s/n): ").strip().lower()
                if borrar in yes:
                    borrado = agenda.pop(nombre)
                    print("Contacto --> " +nombre +": "+ borrado + " --> eliminado de la agenda")
                else:
                    print("No se ha eliminado a nadie de la agenda")
            else:
                print("No encontrado")
        case 4:
            for contacto, tel in agenda.items():
                print(f"- {contacto}: {tel}")
        case 5:
            print("Saliendo...")
            break
        case _:
            print("Opción no válida")
print("=" * 15, "FIN", "=" * 15)
