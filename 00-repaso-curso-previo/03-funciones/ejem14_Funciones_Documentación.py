""" Documentación de funciones (docstrings) """
# Es una buena práctica documentar nuestras funciones utilizando docstrings.
# Los docstrings son cadenas de texto que describen el propósito, los parámetros y el valor de retorno de una función.
# Se colocan inmediatamente después de la definición de la función y se encierran entre triples comillas dobles.
def area_rectangulo(base, altura):
    """
    Calcula el área de un rectángulo.


    Args:
        base (float): La base del rectángulo.
        altura (float): La altura del rectángulo.


    Returns:
        float: El área del rectángulo.
    """
    return base * altura