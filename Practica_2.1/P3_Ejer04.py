import random
num_alea:int=random.randint(0,100);
print(f"Número Random: {num_alea}")
num_user:int = -1
while(num_alea!=num_user):
    num_user=int(input("Introduce un número: "))
    if(num_user<num_alea):
        print("Es mayor que este")
    if(num_user>num_alea):
        print("Es menor!")
    if(num_user==num_alea):
        print("Felicidades! Has acertado")
print("FIN DEL PROGRAMA")