def convertir_espaciado(texto,espacios=1):
    listaTexto = list(texto)
    resultado = ''
    for letra in listaTexto:
        if(letra.isalpha()):
            resultado += letra + ' ' * espacios
        else:
            resultado += letra
    return resultado.strip()


print(convertir_espaciado("Hola, tú"))
print(convertir_espaciado("Hola, mundo!"))
print(convertir_espaciado("Hola, a todos!",2))