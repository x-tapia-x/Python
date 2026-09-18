import random
num_alea:int=random.randint(0,100);
print(f"Número Random: {num_alea}")
num_user:int = -1
intentos:int = 0
while(num_alea!=num_user):
    if(intentos==10):
        print("Has superado los intentos. LOOOOSER")    
    else:
        num_user=int(input("Introduce un número: "))
        if(num_user<num_alea):
            print("Es mayor que este")
        if(num_user>num_alea):
            print("Es menor!")
        if(num_user==num_alea):
            print("Felicidades! Has acertado")
        intentos = intentos+1
print(f"Has usado {intentos} intentos")
print("FIN DEL PROGRAMA")