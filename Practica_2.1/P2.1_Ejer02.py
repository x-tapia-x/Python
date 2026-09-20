
mes:int=0
while(mes<1 or mes>12):
    mes = int(input("Introduce un mes(1-12): "))

    match mes:
        case 1|3|5|6|8|10|12:
            print("1..31")
        case 4|7|9|10:
            print("1..30")
        case 2:
            print("1..28/29")
        case _:
            print("No es un mes, intentalo otra vez")