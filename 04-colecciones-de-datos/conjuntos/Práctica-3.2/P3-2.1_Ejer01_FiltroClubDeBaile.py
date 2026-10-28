import random
from time import sleep


def generar_letra(inicio: int, fin: int):
    print(f"Generando aleatorio {chr(inicio).upper()}-{chr(fin).upper()}:")
    letra = chr(random.randint(inicio, fin))
    return letra.upper()


def pos_encontrado(lista_personas: list, letra):
    # Busca la posicion de la PRIMERA persona en la lista cuyo nombre empiece por la letra o superior a esta
    for i in range(len(lista_personas)):
        if lista_personas[i][0].lower() >= letra.lower():
            print(
                f"{lista_personas[i]}  |  {lista_personas[i][0].lower()} >= {letra.lower()}"
            )
            return i
    return -1


gran_lista: list[str] = [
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
    "Oscar León",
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
    "Jose Arriagacls",
    "Karoll Guzman",
    "Rosa Rodriguez",
]

daw: list[str] = [
    "Kevin Jose Arriaga Hernandez",
    "Joan Ismael Ayala Rodriguez",
    "Luis Enrique Cabrera Lora",
    "Daniel Calatayud Ardila",
    "David Calle Díaz",
    "Alicia Diego Díaz",
    "Bryan Isaac Espinoza Chispon",
    "Sara Aelyn Garay Bocanegra",
    "Karoll Daniela Guzman Trejos",
    "Carlos Alejandro Montaño Guzman",
    "Aarón Morales Gómez",
    "Adrián Ratia Colomer",
    "Sebastian Saco Saba",
    "Edwin Alexander Sarmiento Cerda",
    "Giorgi Siradze",
    "Iker Marcelo Toaquiza Romero",
    "Geison Alexander Tapia Carrera",
    "Rosa Rodriguez García",
    "Yolanda Barrios",
    "Begoña Lopez",
    # repetidos
    "Yolanda Barrios",
    "Daniel Calatayud Ardila",
    "Karoll Daniela Guzman Trejos",
    "Sara Aelyn Garay Bocanegra",
    "Yolanda Barrios",
    "Carlos Alejandro Montaño Guzman",
    "Sara Aelyn Garay Bocanegra",
    "Yolanda Barrios",
]

otras_personas: list[str] = [
    # --- A ---
    "Adrián Alonso",
    "Alejandro Aguilar",
    "Alicia Álvarez",
    # --- B ---
    "Beatriz Blanco",
    "Berta Bravo",
    "Bruno Benítez",
    # --- C ---
    "Carla Cabrera",
    "Carlos Castro",
    "Claudia Cruz",
    "César Cano",
    # --- D ---
    "Daniel Díaz",
    "Daniela Díez",
    "David Domínguez",
    # --- E ---
    "Elena Esteban",
    "Eric Espinoza",
    "Eva Escudero",
    # --- F ---
    "Fabián Ferrer",
    "Felipe Flores",
    "Fernando Fernández",
    "Fiona Fuentes",
    # --- G ---
    "Gabriel Guerrero",
    "Gemma Gómez",
    "Gonzalo García",
    # --- H ---
    "Helena Hidalgo",
    "Hugo Hernández",
    "Héctor Herrero",
    # --- I ---
    "Iker Ibáñez",
    "Inés Iglesias",
    "Iván Izquierdo",
    # --- J ---
    "Javier Jiménez",
    "Joana Pastor",
    "Jorge Jarque",
    "Julia Juárez",
    # --- K ---
    "Karina König",
    "Kevin Krauss",
    "Kilian Klein",
    # --- L ---
    "Laura Lara",
    "Lucas Lozano",
    "Lucía López",
    # --- M ---
    "Manuel Muñoz",
    "María Martínez",
    "Mario Medina",
    "Marta Molina",
    # --- N ---
    "Natalia Navarro",
    "Nico Nieto",
    "Nuria Núñez",
    # --- O ---
    "Olga Ortiz",
    "Omar Osorio",
    "Oscar Ortega",
    # --- P ---
    "Pablo Pérez",
    "Patricia Peña",
    "Paula Prieto",
    "Pelayo Pascual",
    # --- Q ---
    "Quelia Quirós",
    "Quentin Quintero",
    "Quim Quintana",
    # --- R ---
    "Rocío Rodríguez",
    "Rosa Ruiz",
    "Rubén Ramos",
    # --- S ---
    "Sara Santos",
    "Sergio Serrano",
    "Silvia Soler",
    "Sofía Sánchez",
    # --- T ---
    "Tania Trujillo",
    "Teresa Tapia",
    "Tomás Torres",
    # --- U ---
    "Unai Ureña",
    "Urbano Ulloa",
    "Ursula Ugarte",
    # --- V ---
    "Valentin Vicens",
    "Valeria Vázquez",
    "Vera Vega",
    "Víctor Vidal",
    # --- W ---
    "Walter White",
    "Wanda Weber",
    "Wendy Williams",
    # --- X ---
    "Xavier Ximénez",
    "Xenia Xu",
    "Ximena Xi",
    # --- Y ---
    "Yago Yepes",
    "Yazmín Yu",
    "Yolanda Yáñez",
    # --- Z ---
    "Zaira Zúñiga",
    "Zacarías Zambrano",
    "Zoe Zapata",
]

personas_z: list[str] = [
    # --- A-Y: 2 nombres por letra ---
    "Aaron Morales",
    "Adrián Alonso",
    "Beatriz Blanco",
    "Bruno Benítez",
    "Carlos Castro",
    "Claudia Cruz",
    "Daniel Díaz",
    "David Domínguez",
    "Elena Esteban",
    "Eva Escudero",
    "Felipe Flores",
    "Fernando Fernández",
    "Gabriel Guerrero",
    "Gonzalo García",
    "Helena Hidalgo",
    "Hugo Hernández",
    "Iker Ibáñez",
    "Inés Iglesias",
    "Javier Jiménez",
    "Julia Juárez",
    "Kevin Krauss",
    "Kilian Klein",
    "Laura Lara",
    "Lucía López",
    "Manuel Muñoz",
    "María Martínez",
    "Natalia Navarro",
    "Nuria Núñez",
    "Omar Osorio",
    "Oscar Ortega",
    "Pablo Pérez",
    "Paula Prieto",
    "Quentin Quintero",
    "Quim Quintana",
    "Rocío Rodríguez",
    "Rubén Ramos",
    "Sara Santos",
    "Silvia Soler",
    "Tania Trujillo",
    "Tomás Torres",
    "Unai Ureña",
    "Ursula Ugarte",
    "Valeria Vázquez",
    "Víctor Vidal",
    "Walter White",
    "Wanda Weber",
    "Xavier Ximénez",
    "Xenia Xu",
    "Yago Yepes",
    "Yolanda Yáñez",
    # --- 30 Nombres con 'Z' ---
    "Zacarías Zambrano",
    "Zacharias Zeller",
    "Zahira Zerpa",
    "Zahra Zeroual",
    "Zaid Zakar",
    "Zaida Zamora",
    "Zaira Zúñiga",
    "Zakir Zarza",
    "Zaldaña Zepeda",
    "Zamar Zaporozhets",
    "Zandor Zabala",
    "Zaratustra Zas",
    "Zarek Zaidman",
    "Zazil Zavala",
    "Zekeriya Zengin",
    "Zenaida Zurbano",
    "Zenia Zaragoza",
    "Zenón Zorzano",
    "Zero Zubieta",
    "Zeus Zorrilla",
    "Zidan Zidane",
    "Zigor Zarautz",
    "Zita Zabaleta",
    "Zoe Zapata",
    "Zoilo Zunzunegui",
    "Zoraida Zafra",
    "Zosimo Zabala",
    "Zuleika Zurita",
    "Zulema Zalazar",
    "Zulima Zunino",
]

personas_a: list[str] = [
    "Abril",
    "Adela",
    "Adolfo",
    "Adrian",
    "Agustin",
    "Ainhoa",
    "Aitor",
    "Alba",
    "Albert",
    "Alberto",
    "Aldo",
    "Alejandra",
    "Alejandro",
    "Alejo",
    "Alex",
    "Alexander",
    "Alexandra",
    "Alexis",
    "Alfonso",
    "Alicia",
    "Almudena",
    "Alonso",
    "Alvaro",
    "Amalia",
    "Amador",
    "Amanda",
    "Amaya",
    "Amelia",
    "Amparo",
    "Ana",
    "Anabel",
    "Anastasia",
    "Ander",
    "Andra",
    "Andrea",
    "Andres",
    "Angel",
    "Angela",
    "Angeles",
    "Anibal",
    "Anna",
    "Antonio",
    "Antonia",
    "Araceli",
    "Ariadna",
    "Ariel",
    "Armando",
    "Arnaldo",
    "Arturo",
    "Asuncion",
]

personas_r: list[str] = [
    # 82 personas (A - Q)
    "Adela",
    "Adrian",
    "Ainhoa",
    "Alba",
    "Alberto",
    "Alejandro",
    "Alicia",
    "Alvaro",
    "Ana",
    "Andres",
    "Angel",
    "Antonio",
    "Beatriz",
    "Belén",
    "Bernardo",
    "Borja",
    "Bruno",
    "Camila",
    "Carla",
    "Carlos",
    "Carmen",
    "César",
    "Clara",
    "Cristian",
    "Daniel",
    "David",
    "Diego",
    "Elena",
    "Elisa",
    "Emilio",
    "Enrique",
    "Eric",
    "Eva",
    "Fabián",
    "Felipe",
    "Fernando",
    "Francisco",
    "Gabriel",
    "Gonzalo",
    "Guillermo",
    "Hector",
    "Hugo",
    "Inés",
    "Irene",
    "Ismael",
    "Ivan",
    "Jaime",
    "Javier",
    "Jesús",
    "Joaquín",
    "Jorge",
    "José",
    "Juan",
    "Julia",
    "Laura",
    "Leo",
    "Lucía",
    "Luis",
    "Manuel",
    "Marco",
    "Marcos",
    "María",
    "Marta",
    "Mateo",
    "Miguel",
    "Mónica",
    "Natalia",
    "Nicolás",
    "Nuria",
    "Olga",
    "Omar",
    "Pablo",
    "Patricia",
    "Paula",
    "Pedro",
    "Pilar",
    "Gonzalo",
    "Quique",
    "Quintín",
    "Quirino",
    "Quiteria",
    "Qasem",
    # 30 personas que empiezan por R (al final)
    "Rafael",
    "Ramiro",
    "Ramon",
    "Raquel",
    "Raul",
    "Rebeca",
    "Regina",
    "Renata",
    "Renato",
    "Ricard",
    "Ricardo",
    "Rita",
    "Roberto",
    "Rocio",
    "Rodrigo",
    "Rogelio",
    "Rolan",
    "Roldan",
    "Roman",
    "Romualdo",
    "Roque",
    "Rosa",
    "Rosalia",
    "Rosana",
    "Rosario",
    "Ruben",
    "Rene",
    "Rufino",
    "Ruperto",
    "Ruth",
]

lista_de_espera: list[str] = []
TOPE_AFORO = 25
personas_apuntadas = personas_a

print(f"Total de nombres en la lista: {len(personas_apuntadas)}")
personas_apuntadas = set(personas_apuntadas)
print(f"Nombres únicos (sin duplicados): {len(personas_apuntadas)}")
personas_apuntadas = list(personas_apuntadas)
personas_apuntadas.sort()
print("Personas ordenadas: ")
print("-" * 40)
print(personas_apuntadas)
print("-" * 40)

letras_seleccionadas: list[str] = []
letra: chr = "A"

while len(personas_apuntadas) > TOPE_AFORO:
    print("=" * 40)
    fin: chr = (personas_apuntadas[-1][0])
    letra = generar_letra(ord(letra),ord(fin))
    print(f"LETRA ALEATORIA: {letra}")
    pos: int = pos_encontrado(personas_apuntadas, letra)
    if pos == -1:
        print("No se han encontrado nombres con esa inicial ni posteriores")
        # si no se encuentran nombres con esa letra, no añadimos esa letra como letra seleccinada, seguimos en el bucle
    else:
        if pos == 0:
            print("Se ha encontrado la misma letra")
            if personas_apuntadas[0][0].upper() == personas_apuntadas[-1][0].upper():
                print("Todas las personas que quedan tienen la misma inicial")
                # seleccionamos alfabeticamente
                exceso: int = len(personas_apuntadas) - TOPE_AFORO
                lista_de_espera = personas_apuntadas[exceso:-1]
                personas_apuntadas = personas_apuntadas[0:exceso]
                break
        else:
            print(f"Encontrado en: {pos}/{len(personas_apuntadas)}")
            letras_seleccionadas.append(letra)
            print("LETRAS YA SELECCIONADAS")
            print(letras_seleccionadas)
            print("======= Lista de espera")
            lista_de_espera.extend(personas_apuntadas[:pos])
            # Se envían a la lista de espera las personas anteriores a 'pos
            print("-" * 20)
            print(lista_de_espera)
            print("-" * 20)

            print()
            personas_apuntadas = personas_apuntadas[pos:]
            # Se conservan las personas a partir de 'pos'. Incluye a 'pos'
            print("======= Personas apuntadas")
            print("-" * 20)
            print(personas_apuntadas)
            print("-" * 20)

            if len(personas_apuntadas) > TOPE_AFORO:
                print(
                    f"AUN NO! Estas personas superan el tope({len(personas_apuntadas)}/{TOPE_AFORO}), volvemos a seleccionar"
                )

    sleep(5)
    print()

if len(personas_apuntadas) == TOPE_AFORO:
    print("Aforo Completo")
else:
    print(
        f"Aforo incompleto({len(personas_apuntadas)}/{TOPE_AFORO}), agregamos la lista"
    )
    faltan = TOPE_AFORO - len(personas_apuntadas)
    personas_apuntadas.extend(lista_de_espera[:faltan])
    # añadimos las persona que faltan, desde la primera hasta la cantidad que faltan
    # anteriores a faltan
print("=" * 40)
print("Finalmente hemos obtenido esta lista de espera")
for i, persona in enumerate(personas_apuntadas):
    print(f"{i + 1}): {persona}")
