personasApuntadas: list[str] = [
    # --- Bloque 1: 30 nombres ---
    "Lucía García",
    "Carlos Rodríguez",
    "María López",
    "Alejandro Pérez",
    "Sofía González",
    "David Martínez",
    "Elena Sánchez",
    "Javier Fernández",
    "Paula Gómez",
    "Daniel Martín",
    "Valeria Jiménez",
    "Hugo Ruiz",
    "Alba Hernández",
    "Alvaro Díaz",
    "Carmen Moreno",
    "Adrián Muñoz",
    "Claudia Álvarez",
    "Pablo Romero",
    "Marta Alonso",
    "Diego Gutiérrez",
    "Sara Navarro",
    "Mateo Torres",
    "Laura Domínguez",
    "Leo Vázquez",
    "Irene Ramos",
    "Manuel Gil",
    "Julia Ramírez",
    "Gonzalo Serrano",
    "Natalia Blanco",
    "Marcos Molina",
    # --- Nombres Repetidos (10 repeticiones) ---
    "Lucía García",
    "Carlos Rodríguez",
    "María López",
    "Alejandro Pérez",
    "Sofía González",
    "David Martínez",
    "Elena Sánchez",
    "Javier Fernández",
    "Paula Gómez",
    "Daniel Martín",
    # --- Bloque 2: 30 nombres ---
    "Emma Morales",
    "Lucas Suárez",
    "Carla Ortega",
    "Mario Delgado",
    "Daniela Castro",
    "Santi Ortíz",
    "Noa Marín",
    "Iker Rubio",
    "Ainhoa Núñez",
    "Bruno Medina",
    "Aitana Castillo",
    "Alex Cortés",
    "Vera Lozano",
    "Gael Guerrero",
    "Lara Cano",
    "Jorge Prieto",
    "Celia Méndez",
    "Rubén Cruz",
    "Marina Calvo",
    "Iván Gallego",
    "Ariadna Vidal",
    "Óscar León",
    "Nerea Herrera",
    "Marcos Peña",
    "Inés Flores",
    "Pau Cabrera",
    "Eva Campos",
    "Raúl Vega",
    "Rocío Fuentes",
    "Guillermo Carrasco",
    # --- Nombres Repetidos (10 repeticiones más) ---
    "Lucía García",
    "Carlos Rodríguez",
    "María López",
    "Alejandro Pérez",
    "Sofía González",
    "Emma Morales",
    "Lucas Suárez",
    "Carla Ortega",
    "Mario Delgado",
    "Daniela Castro",
    # --- Bloque 3: 22 nombres finales ---
    "Mireia Díez",
    "Pelayo Reyes",
    "Nuria Caballero",
    "Saúl Nieto",
    "Leire Aguilar",
    "Unai Pascual",
    "Berta Santana",
    "Aitor Herrero",
    "Carlota Montero",
    "Eric Hidalgo",
    "Candela Giménez",
    "Joel Ibáñez",
    "Clara Izquierdo",
    "Arnau Vicente",
    "Elia Soler",
    "Pol Esteban",
    "Nia Bravo",
    "Martí Gallardo",
    "Laia Rivas",
    "Jan Pastor",
    "Ona Sáez",
    "Biel Lorenzo",
    "Silvia Santamaría",
    "Héctor Santos",
    "Alicia Parra",
    "Adriana Iglesias",
    "Nacho Solís",
    "Gemma Mora",
    "Fernando Cruz",
    "Esther Marín",
    "Erica Bravo",
    "Samuel Benítez",
    "Geison Tapia",
    "Gio Siradzie",
    "Alicia Diego",
    "Aaron Morales",
    "Daniel Calatayud",
    "Iker Toaquiza",
    "Edwin Sarmiento",
    "Franklin Bonilla",
    "Karoll Guzman",
    "Rosa Rodriguez",
]

# Comprobaciones útiles
print(f"Total de nombres en la lista: {len(personasApuntadas)}")
print(f"Nombres únicos (sin duplicados): {len(set(personasApuntadas))}")

import random
import string

# string.ascii_letters contiene todas las letras: 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'


listaDeEspera:list[str] =[]

topeAforo = 25


personasApuntadas = list(set(personasApuntadas))
personasApuntadas.sort()
print("Personas ordenadas: ")
print(personasApuntadas)

letrasSeleccionadas:list[str]=[]

while len(personasApuntadas) > topeAforo:
    letra = random.choice(string.ascii_letters)
    letra = letra.upper()
    print(f"LETRA RANDOM {letra}")
    while len(letrasSeleccionadas) != 0 and letra < letrasSeleccionadas[-1]:
        # len(letrasSeleccionadas) != 0 para validad que tengo letras en la lista, inicalmente no tenremos nad apor eso pongo esto
        # letra < letrasSeleccionadas[-1] para que la nueva letra aleatoria no sea menor a la actual <= vendría mejor para que no se produzca bucle
        print(f"Letra '{letra}' no válida (es anterior o igual a '{letrasSeleccionadas[-1]}'). Generando otra...")
        letra = random.choice(string.ascii_letters)
        letra = letra.upper()
    
    print(f"Letra aleatoria válida: {letra}")
    letrasSeleccionadas.append(letra)
    print("LETRAS")
    print(letrasSeleccionadas)
        
    pos: int = 0

    for i in range(len(personasApuntadas)):
        if personasApuntadas[i][0].lower() >= letra.lower():
            pos = i
            break
    # print(f"Encontrado en: {pos}")

    print("======= Lista de espera")
    listaDeEspera.extend(personasApuntadas[:pos])
    print(listaDeEspera)
    personasApuntadas = personasApuntadas[pos:]
    print("======= Personas apuntadas")
    print(personasApuntadas)
    if len(personasApuntadas) > topeAforo:        
        print("Estas personas superan el tope, volvemos a seleccionar")

if(personasApuntadas==topeAforo):
    print("Aforo Completo")
else:
    print("Aforo incompleto, agregamos la lista")
    faltan = topeAforo - len(personasApuntadas)
    personasApuntadas.extend(listaDeEspera[:faltan])            
print("="*20)
print("Finalmente hemos obtenido esta lista")
for i, persona in enumerate(personasApuntadas):
    print(f"{i}): {persona}")
