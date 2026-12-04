from validaciones import *


usuarios_a_validar = [
    ("usuario1", "passwd1"),
    ("usu", "pass"),
    ("usuario2", "passwd2"),
    ("usuario3", "passwd3"),
    ("usuario3", "repe"),
    ("usuario4", "passwd4"),
    ("usuario5", "passwd5"),
    ("usuario5", "repe"),
    ("usuario6", "passwd6"),
]

for tupla_u in usuarios_a_validar:
    nombre, contraseña = tupla_u
    if(validarNombre(nombre)):
        print(f"Nombre de usuario {nombre} correcto")
    else:
        print(f"Nombre de usuario {nombre} no valido")
