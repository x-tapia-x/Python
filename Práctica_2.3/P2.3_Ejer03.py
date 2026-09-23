def escribir_centrado(texto, ancho=80, subrayado=False, subrayado_caracter='='):
    if len(texto) >= ancho:
        return texto
    else:
        espacios = (ancho - len(texto)) // 2
        resultado = ' ' * espacios + texto + ' ' * espacios
        if subrayado:
            resultado += '\n' + ' ' * espacios + subrayado_caracter * len(texto)
        return resultado
    
texto = escribir_centrado("Hola, mundo!")
print(texto)

print(escribir_centrado("Hola mundo.",100,  subrayado=True, subrayado_caracter='*'))
print(escribir_centrado("Este es un texto centrado con subrayado.",  subrayado=True, subrayado_caracter='-'))