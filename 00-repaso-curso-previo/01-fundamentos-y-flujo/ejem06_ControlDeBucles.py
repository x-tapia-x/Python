""" BREAK """
print("Uso del Break: ")
contador = 0
while True:
    print(contador)
    contador += 1
    if contador == 7:
        break

""" CONTINUE """
print("Uso del CONTINUE: ")
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)
    
""" PASS """
print("Uso del PASS: ")
for i in range(5):
    # print(i)
    pass