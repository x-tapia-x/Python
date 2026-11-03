alumno = {
    "nombre": "Juan Santos",
    "edad": 21,
    "asignaturas": ["Servidor", "Cliente", "Despliegue"],
}

print(alumno)
print(alumno["nombre"])
alumno["edad"] += 1
print(alumno["asignaturas"])
print(alumno["asignaturas"][0])

alumno["numeroMatricula"] = 1234
print(alumno["numeroMatricula"])
print(alumno)
print(alumno.popitem())
print(alumno)

print("Claves")
for c in alumno: # o alumno.keys() 
    print(f"{c} - {alumno[c]}")
    
print("Valores")
for c in alumno.values():
    print(c)
    
print("Todo: (clave, valor) en una tupla")
for i in alumno.items():
    print(i)