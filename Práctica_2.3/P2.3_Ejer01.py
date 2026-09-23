def imprimirRectangulo(base, altura, caracter='*'):
    for i in range(altura):
        print((caracter + ' ') * base)
        
imprimirRectangulo(5, 3)
imprimirRectangulo(5, 3, "+")
imprimirRectangulo(5, 3, "Hola amigoss!")