# texto = input("Escribe un texto: ")
texto = "FundamentosDePython"

# 1. Extraer "Fundamentos" con rebanado positivo (índices 0 al 11)
primera_palabra = texto[0:11]
print(primera_palabra)  # Salida: Fundamentos

# 2. Extraer "Python" usando únicamente índices negativos (-6 al final)
palabra_final = texto[-6:]
print(palabra_final)  # Salida: Python

# 3. Invertir la cadena completa usando un paso negativo (-1)
cadena_invertida = texto[::-1]
print(cadena_invertida)  # Salida: nohtyPeD sotnemadnuF

# 4. Extraer un carácter de cada dos desde el inicio (paso de 2)
un_caracter_de_dos = texto[::2]
print(un_caracter_de_dos)  # Salida: FnaetoDeto