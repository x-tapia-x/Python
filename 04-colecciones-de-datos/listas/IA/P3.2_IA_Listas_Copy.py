a = [[1, 2], [3, 4]]
b = a.copy()  # Copia superficial

# Si modificamos la sublista interna a través de 'b':
b[0].append(99)

print(f"a: {a}")  # [[1, 2, 99], [3, 4]] -> ¡La lista original 'a' TAMBIÉN se modificó!
print(f"b: {b}")  # [[1, 2, 99], [3, 4]]

import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)  # Copia por valor completa (recursiva)

# Modificamos la sublista interna a través de 'b':
b[0].append(99)

print(f"a: {a}")  # [[1, 2], [3, 4]] -> La lista original 'a' se mantiene intacta
print(f"b: {b}")  # [[1, 2, 99], [3, 4]]