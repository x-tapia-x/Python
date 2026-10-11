def segundos_de_horas_minutos_segundos(horas, minutos=0, segundos=0):
    """
    Convierte horas, minutos y segundos a segundos.

    Parámetros:
    horas (int): Número de horas.
    minutos (int, opcional): Número de minutos. Por defecto es 0.
    segundos (int, opcional): Número de segundos. Por defecto es 0.

    Retorna:
    int: Total de segundos.
    """
    total_segundos = (horas * 3600) + (minutos * 60) + segundos
    return total_segundos

def horas_minutos_segundos_de_segundos(segundos):
    """
    Convierte segundos a horas, minutos y segundos.

    Parámetros:
    segundos (int): Número de segundos.

    Retorna:
    tuple: Una tupla con horas, minutos y segundos.
    """
    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    segundos_restantes = segundos % 60
    return horas, minutos, segundos_restantes

horas = 2
minutos = 30
segundos = 15

total_segundos = segundos_de_horas_minutos_segundos(horas, minutos, segundos)
print(f"{horas} horas, {minutos} minutos y {segundos} segundos equivalen a {total_segundos} segundos.")


total_segundos = 9015
horas, minutos, segundos_restantes = horas_minutos_segundos_de_segundos(total_segundos)
print(f"{total_segundos} segundos equivalen a {horas} horas, {minutos} minutos y {segundos_restantes} segundos.")

horas = int(input("Ingrese el número de horas: "))
minutos = int(input("Ingrese el número de minutos: "))
segundos = int(input("Ingrese el número de segundos: "))
total_segundos = segundos_de_horas_minutos_segundos(horas, minutos, segundos)
print(f"{horas} horas, {minutos} minutos y {segundos} segundos equivalen a {total_segundos} segundos.")