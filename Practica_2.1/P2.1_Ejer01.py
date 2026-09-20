dinero:int = int(input("Dinero a retirar: "))
COMISION_X_FRACCION:int = 10;

fraccion=(dinero//1000)+1;
comision = COMISION_X_FRACCION * fraccion
total_retirar = dinero -comision

print(f"Comision Por fraccion: {COMISION_X_FRACCION}")
print(f"Facciones: {fraccion}")
print(f"Comision TOTAL: {comision}")
print(f"TOTAL A RETIRAR: {total_retirar}")
