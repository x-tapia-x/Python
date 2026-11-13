usuarios_vacio: dict = {}

usuarios_enunciado: dict = {
    "tapia22": {
        "nombre": "Geison",
        "apellido": "Tapia",
        "password": "gt1234.",
    },
    "aaron20": {
        "nombre": "Aaron",
        "apellido": "Morales",
        "password": "am1234.",
    },
    "gio27": {
        "nombre": "Giorgi",
        "apellido": "Siradzie",
        "password": "gs1234.",
    },
}

usuarios = usuarios_enunciado


u_nombre: str
u_apellido: str
u_password: str
u_user: str
opt: int = 0

while opt != 5:
    print("=== GESTION DE USUARIOS ===")
    print("1. Añadir usuario")
    print("2. Eliminar usuario")
    print("3. Cambiar contraseña")
    print("4. Listar usuarios")
    print("5. Salir")
    opt = int(input("Opción Elegida: "))

    match opt:
        case 1:
            u_user = input("Usuario: ")
            if usuarios.get(u_user):
                print("Ya existe")
            else:
                u_nombre = input("Nombre: ")
                u_apellido = input("Apellido: ")
                u_password = input("Contraseña: ")
                user = {
                    "nombre": u_nombre,
                    "apellido": u_apellido,
                    "password": u_password,
                }
                usuarios.update({u_user: user})
                print("Usuario agregado con exito")
        case 2:
            u_user = input("Usuario: ")
            if usuarios.get(u_user):
                u_datos:dict = usuarios.pop(u_user)
                print(u_user, "eliminado")
                print("Datos: ")
                print(u_datos)
            else:
                print("No existe")
        case 3:
            u_user = input("Usuario: ")
            if usuarios.get(u_user):
                u_new_pass:str=input("Nueva contraseña: ")
                usuarios[u_user]["password"] = u_new_pass
                print("Contraseña cambiada con exito")
            else:
                print("No existe")
        case 4:
            for user, datos in usuarios.items():
                print("== Usuario: ",user)
                print("Nombre: ",datos["nombre"])
                print("Apellido: ",datos["apellido"])
                print("Contraseña: ",datos["password"])
        case 5:
            print("Saliendo")
        case _:
            print("Opcion no valida")

print("=== FIN DEL PROGRAMA ===")