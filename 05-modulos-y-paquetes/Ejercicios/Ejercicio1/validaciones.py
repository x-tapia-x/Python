def validarNombre(nombre:str):
    if(not(len(nombre) >= 6 and len(nombre) <= 12)):
        return False
    if(not nombre.isascii()):
        return False
    return True