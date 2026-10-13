a = [1, 2, 3]
b = a
c = list(a)
b.append(4)
c.remove(2)
print(f"a: {a}") # [1, 2, 3, 4]
print(f"b: {b}") # [1, 2, 3, 4]
print(f"c: {c}") # [1, 3]