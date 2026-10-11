calificacion = 85

if calificacion >= 90:
   print ("Excelente")
elif calificacion >= 80:
   print ("Muy bueno")
elif calificacion >= 70:
   print ("Bueno")
else:
   print ("Necesita mejorar")
  
edad = 20
if edad < 18:
    print("Eres menor de edad")
elif edad >= 18 and edad < 60:
    print("Eres un adulto.")
elif edad > 15:
    # Nunca va a ocurrir, elif mal usado
    print("Mayor de 15 años")
elif edad == 60:
    print("¡Feliz cumpleaños!")
else:
    print("Eres adulto mayor")