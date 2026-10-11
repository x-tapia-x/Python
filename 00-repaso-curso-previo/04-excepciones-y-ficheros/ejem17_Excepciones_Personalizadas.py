""" Excepciones personalizadas """
# Además de las excepciones incorporadas en Python, también puedes crear tus propias excepciones personalizadas. 
# Esto es útil cuando deseas manejar situaciones específicas de tu programa.
# Para crear una excepción personalizada, debes crear una clase que herede de la clase base Exception o de una de sus subclases.
def funcion(edad):
    # Código que puede generar una excepción personalizada
    if edad<0:
        raise Exception("Edad negativa")

try:
    edad = -1
    funcion(edad)
except Exception as e:
    print(f"Error: {str(e)}")
# En este ejemplo, se define una función llamada funcion(). 
# Dentro de la función, se verifica una condición y, si se cumple, se genera una excepción utilizando la declaración raise. 
# En lugar de crear una clase personalizada, se utiliza directamente la clase base Exception para generar la excepción.