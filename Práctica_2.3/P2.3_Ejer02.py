def imprimir_triangulo(n, caracter='*'):
    # funcion con caracter por defecto '*'
    for i in range(1, n + 1):
        # aqui se imprime el triángulo de asteriscos pero desde la base hasta la punta
        print(caracter * i)

def imprimir_triangulo_invertido(n, caracter='*'):
    # funcion con caracter por defecto '*'
    for i in range(n, 0, -1):
        # aqui se imprime el triángulo de asteriscos pero desde la punta hasta la base
        print(caracter * i)
        
        
imprimir_triangulo(3)
imprimir_triangulo_invertido(3)