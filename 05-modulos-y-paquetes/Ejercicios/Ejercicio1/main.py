from validaciones import *


usuarios_a_validar = [
    ("usuario1", "Aa1234567."),
    ("usu", "p1."),
    ("usuario2", "Bb1234567."),
    ("usuario3", "Cc1234567."),
    ("usuario3", "repetidas"),
    ("usuario4", "Dd1234567."),
    ("usuario5", "Ff1234567."),
    ("usuario5", "123456789"),
    ("usuario6", "Gg12345679"),
    ("usu12+/12", "Hh1234567."),
    ("usuario5", "Ff1234567."),
    ("usuario123456", "Aa1234567."),
    ("usuario7", "Ii1234567."),
    ("usuario8", "Ii1234567."),
]

usuarios = {}
for tupla_u in usuarios_a_validar:
    nombre, contraseña = tupla_u
    print(tupla_u)
    resultado = validarNombre(nombre)
    if resultado is True: 
        # 'is' asegura que sea literalmente 'True', ya que con == se puede condiserar el numero '1' como valido
        resultado = validarContraseña(contraseña)
        if resultado is True:
            print("Usuario Válido")
            if(usuarios.get(nombre)):
                print("Usuario repetido")
            else:
                if contraseña in usuarios.values():
                    print("Contraseña ya usada")
                else:
                    usuarios[nombre] = contraseña
        else:
            print(resultado)
    else:
        print(resultado)
        
print(usuarios)
