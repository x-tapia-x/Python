def validarNombre(nombre:str):
    if len(nombre) < 6:
        return "El nombre de usuario debe contener al menos 6 caracteres"
    if len(nombre) > 12:
        return "El nombre de usuario no puede contener más de 12 caracteres"
    if not nombre.isalnum():
        return "El nombre de usuario puede contener solo letras y números"
    return True

def validarContraseña(contraseña:str):
    tiene_minuscula = any(c.islower() for c in contraseña)
    tiene_mayuscula = any(c.isupper() for c in contraseña)
    tiene_numero = any(c.isdigit() for c in contraseña)
    tiene_simbolo = any(not c.isalnum() for c in contraseña)

    if not (tiene_minuscula and tiene_mayuscula and tiene_numero and tiene_simbolo):
        return "La contraseña elegida no es segura"
        
    return True