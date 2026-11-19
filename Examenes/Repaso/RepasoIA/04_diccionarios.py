"""
GUÍA PRÁCTICA PYTHON — 04. TIPOS DE DATOS MAPA (DICCIONARIOS)
Basado en: "4. Tipos de datos mapa.pdf"
"""

print("\n=== 1. CREAR DICCIONARIOS ===")

# Un diccionario guarda pares clave: valor.
# Es mutable. Se accede por clave, no por posición.
capitales = {"Francia": "París", "Italia": "Roma", "España": "Madrid"}
print(capitales)
print(capitales["Italia"])  # Roma

# También puede crearse con dict().
persona = dict(nombre="Ana", edad=20, ciudad="Madrid")
print(persona)

# dict() permite convertir una lista de tuplas en diccionario.
pares = [("a", 1), ("b", 2), ("c", 3)]
tabla = dict(pares)
print(tabla)

# Las claves deben ser hashables (normalmente inmutables):
# str, int o tuplas de elementos hashables. Una lista no puede ser clave.
ejemplo = {"nombre": "Luis", 7: "siete", (2025, 11): "noviembre"}
print(ejemplo)


print("\n=== 2. CONSULTAR, MODIFICAR Y LONGITUD ===")

producto = {
    "nombre": "Portátil",
    "precio": 1299.99,
    "stock": 45,
    "categoria": "Electrónica",
}

print(len(producto))  # número de pares clave-valor
print(producto["nombre"])  # consulta por clave
producto["precio"] = 1199.99  # modifica una clave existente
print(producto["precio"])

# Si la clave no existe, producto["fabricante"] provoca KeyError.
# get() evita el error y devuelve None si no existe.
print(producto.get("fabricante"))  # None
print(producto.get("fabricante", "Desconocido"))  # valor por defecto

# Ejemplo de acceso protegido mediante try/except.
try:
    print(producto["fabricante"])
except KeyError as error:
    print("No existe esa clave:", error)


print("\n=== 3. AÑADIR Y ACTUALIZAR ===")

usuario = {"username": "ana20", "rol": "alumna"}

# Si la clave no existe, la crea; si existe, cambia su valor.
usuario["email"] = "ana@email.com"
usuario["rol"] = "administradora"
print(usuario)

# setdefault(clave, valor): añade solo si la clave no existe.
# Devuelve el valor que queda asociado a esa clave.
resultado = usuario.setdefault("pais", "España")
print(resultado)
usuario.setdefault("rol", "invitada")  # no sustituye el rol existente
print(usuario)

# update() agrega o actualiza varios pares a la vez.
usuario.update({"curso": "DAW", "nivel": 1})
print(usuario)

# update también acepta una lista de tuplas.
usuario.update([("proyectos", 3), ("nota", 8.5)])
print(usuario)


print("\n=== 4. ELIMINAR ELEMENTOS ===")

datos = {"a": 1, "b": 2, "c": 3, "d": 4}

# pop(clave): elimina esa clave y devuelve su valor.
valor = datos.pop("b")
print("Valor extraído:", valor)
print(datos)

# popitem(): elimina y devuelve el último par insertado.
par = datos.popitem()
print("Par extraído:", par)
print(datos)

# del elimina una clave sin devolver el valor.
del datos["a"]
print(datos)

# clear() vacía el diccionario.
datos.clear()
print(datos)  # {}


print("\n=== 5. PERTENENCIA Y COPIA ===")

notas = {"Ana": 8, "Luis": 6}
print("Ana" in notas)  # True: comprueba claves
print("Eva" not in notas)  # True

# copy() crea otro diccionario (copia superficial).
copia = notas.copy()
notas["Ana"] = 10
print("Original:", notas)
print("Copia:", copia)  # mantiene el valor anterior


print("\n=== 6. RECORRER CLAVES, VALORES Y PARES ===")

experimento = {
    "modelo": "RandomForest",
    "accuracy": 0.94,
    "precision": 0.91,
    "recall": 0.89,
}

# Recorrer directamente el diccionario recorre sus claves.
for clave in experimento:
    print(clave)

# keys() devuelve las claves.
for clave in experimento.keys():
    print("Clave:", clave)

# values() devuelve los valores.
for valor in experimento.values():
    print("Valor:", valor)

# items() devuelve pares (clave, valor), ideal para desempaquetar.
for metrica, valor in experimento.items():
    print(metrica, "->", valor)

# Formatear porcentajes si el valor es float.
for metrica, valor in experimento.items():
    if isinstance(valor, float):
        print(f"{metrica}: {valor:.2%}")


print("\n=== 7. OPERACIONES DE CONJUNTO CON LAS CLAVES ===")

dic1 = {"a": 1, "b": 2, "c": 3}
dic2 = {"b": 20, "c": 30, "d": 4}

print(dic1.keys() & dic2.keys())  # intersección: claves comunes
print(dic1.keys() | dic2.keys())  # unión: todas las claves
print(dic1.keys() - dic2.keys())  # diferencia: solo las de dic1
print(dic1.keys() ^ dic2.keys())  # diferencia simétrica


print("\n=== 8. DICCIONARIOS ANIDADOS Y LISTAS COMO VALORES ===")

alumno = {
    "nombre": "Ana",
    "notas": [8, 9, 7],
    "direccion": {"ciudad": "Madrid", "cp": "28001"},
}

print(alumno["notas"])
print(alumno["notas"][1])  # segunda nota
print(alumno["direccion"]["ciudad"])  # acceder a diccionario interior

# Modificar una lista que está dentro del diccionario.
alumno["notas"].append(10)
print(alumno["notas"])

# Crear un diccionario con varias claves y un valor inicial común.
claves = ["lunes", "martes", "miércoles"]
semana = dict.fromkeys(claves, 0)
print(semana)
