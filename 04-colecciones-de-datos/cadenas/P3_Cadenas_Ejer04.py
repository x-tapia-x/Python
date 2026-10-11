""" Usando una lista
def esPalindromo(c):
    lista = list(c)
    lista2 = list(c)
    lista2.reverse()
    print(f"l1 {lista}")
    print(f"l2 {lista2}")
    return lista==lista2
"""

"""
    Usando slicing
"""
def esPalindromo(c):
    c = c.upper().replace(" ", "")
    # para ingnorar las diferencias entre mayusculas y minusculas y los espacios en blanco
    return c == c[::-1]

cadenas = ["reconocer","hola","ana","Ana","Holacaracola","Anita lava la tina"]
for c in cadenas:
    palindromo =  esPalindromo(c)
    if palindromo:
        print(f"{c} es palíndromo")
    else: 
        print(f"{c} NO es palíndromo")
