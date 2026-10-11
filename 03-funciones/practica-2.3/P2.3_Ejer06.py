def convertir(*args):
    if(len(args) == 3):
        horas = args[0]
        minutos = args[1]
        segundos = args[2]
        segundos_totales = (horas * 3600) + (minutos * 60) + segundos
        return segundos_totales
    elif(len(args) == 1):
        segundos = args[0]
        horas = segundos // 3600
        minutos = (segundos % 3600) // 60
        segundos = segundos % 60
        return horas, minutos, segundos
    else:
        raise ValueError("Número de argumentos inválido. Se esperan 1 o 3 argumentos.")
    
print(convertir(2, 30, 15))  # Convierte 2 horas, 30 minutos y 15 segundos a segundos
horas, minutos, segundos = convertir(9015)  # Convierte 9015 segundos a horas, minutos y segundos
print(f"{horas} horas, {minutos} minutos y {segundos} segundos.")