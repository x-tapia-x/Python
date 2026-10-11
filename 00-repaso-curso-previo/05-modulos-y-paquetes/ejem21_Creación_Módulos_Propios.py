""" Creación de módulos propios """
# Además de utilizar los módulos estándar de Python, 
# también podemos crear nuestros propios módulos para organizar y reutilizar nuestro código.

## Crear y utilizar módulos personalizados
# Para crear un módulo personalizado, simplemente creamos un nuevo archivo Python con el nombre deseado y definimos las funciones, 
# clases y variables que queremos incluir en el módulo. 
# Por ejemplo, creamos un archivo (en el mismo directorio donde estamos ejecutando Python) 
# llamado mi_modulo.py con el siguiente contenido:

# Luego, podemos importar y utilizar las funciones definidas en mi_modulo.py en otro archivo Python.

import mi_modulo
mi_modulo.saludar("Juan")  # Imprime "Hola, Juan!"
resultado = mi_modulo.calcular_suma(5, 3)
print(resultado)  # Imprime 8
# En este ejemplo, se importa el módulo mi_modulo y se utilizan las funciones saludar() y calcular_suma() definidas en él.