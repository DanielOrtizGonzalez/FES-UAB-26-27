###
# EXERCICIS - CSV
# Utilitza csv, UTF-8, newline="" i una carpeta temporal per a les proves.
###

# Exercici 1 - Bàsic - Taula de tensions
# Implementa desar_tensions(ruta, tensions) amb csv.writer.
# Escriu la capçalera ["sensor", "volts"] i les files rebudes.
# Amb les dades següents, csv.reader ha de recuperar
# [["sensor", "volts"], ["V1", "3.3"], ["V2", "5.0"]].
# Una llista buida ha de produir només la capçalera.
"""
# Primer de tot importem el mòdul csv i preparem les dades d'exemple.
import csv
tensions = [("V1", 3.3), ("V2", 5.0)]

def desar_tensions(ruta, tensions):
    # Obrim el fixer en mode write ("w") amb newline="" i codificació UTF-8. 
    with open(ruta, mode="w", newline="", encoding="utf-8") as fitxer:
        escriptor = csv.writer(fitxer)

        # Escriurem la capçalera obligatòria
        escriptor.writerow(["sensor", "volts"])

        # Escrurem totes les files rebudes de cop
        escriptor.writerows(tensions)

desar_tensions("tensions.csv", tensions)

# Llegirem l'arxiu creat per comprovar el resultat.
with open("tensions.csv", mode="r", newline="", encoding="utf-8") as fitxer:
    lector = csv.reader(fitxer)
    resultat = list(lector)
    # Ha de mostrar [["sensor", "volts"], ["V1", "3.3"], ["V2", "5.0"]]
    print(resultat) 
"""
# Exercici 2 - Bàsic - Selecció per llindar
# Implementa sensors_en_alerta(ruta, llindar) amb csv.DictReader.
# El CSV d'entrada té la capçalera sensor,valor,unitat i valors finits vàlids.
# Retorna els noms amb valor >= llindar, conservant l'ordre del fitxer.
# Amb les lectures següents i llindar 25.0 s'espera ["T2", "T3"].
# Amb només capçalera s'espera []. El valor igual al llindar s'inclou.
"""
# Primer de tot importarem el mòdul csv i prepararem les dades d'exemple.
import csv
lectures = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T2", "valor": 25.0, "unitat": "°C"},
    {"sensor": "T3", "valor": 26.0, "unitat": "°C"},
]
llindar = 25.0

# Definirem la funció, que rep les dades "ruta" i "llindar"
def sensors_en_alerta(ruta, llindar):
    # Crearem una llista buida per emmagatzemar els sensors que superen el llindar
    alertes = []
    # Obrirem el fitxer en mode lectura ("r") amb newline="" i codificació UTF-8.
    with open(ruta, mode="r", newline="", encoding="utf-8") as fitxer:
        # Crearem un lector de diccionaris sobre l'arxiu. 
        # DictReader el que ens permet es llegir automaticament la primera fila del CSV 
        # i la fa servir com les claus d'un diccionari per cada fila següent.
        lector = csv.DictReader(fitxer)
        # Crearem un bucle que recorrerà el fitxer fila per fila.
        for fila in lector:
            # Comprovarem que les dades que arriben no superan el valor llindar.
            if float(fila["valor"]) >= llindar:
                alertes.append(fila["sensor"])
    # Retornem la llista de sensors que superen el llindar.
    return alertes

# Ara comprovarem que la funció creada funciona correctament.
comprobar_alertes = sensors_en_alerta("lectures.csv", llindar)

# Crea el fixer "lectures.csv" amb les dades per poder comprovar la funció.
with open("lectures.csv", mode="w", newline="", encoding="utf-8") as fitxer:
    # Crearem un escriptor de diccionaris.
    # DictWriter ens permet escriure un diccionari com una fila del CSV,
    # utilitzant les claus del diccionari com a capçalera.
    escriptor = csv.DictWriter(fitxer, fieldnames=["sensor", "valro", "unitat"])
    # Amb "writeheader()" ens permet escriure la primera línia del fitxer
    escriptor.writeheader()
    # Amb "writerows()" escriu totes les files del diccionari a l'arxiu.
    escriptor.writerows(lectures)
# Ara comprovarem que la funció creada funciona correctament.
comrovar_alertes = sensors_en_alerta("lectures.csv", llindar)
print(comprobar_alertes)  # Ha de mostrar ["T2", "T3"]

# Obre l'arxiu, pero ara el llegirem. Convertirem totes les línies del fitxer
# en una llista de llistes, per poder inspeccionar com es guarda el contingut del fitxer.
with open("lectures.csv", mode="r", newline="", encoding="utf-8") as fitxer:
    lector = csv.reader(fitxer)
    resultat = list(lector)
    # Ha de mostrar [["sensor", "valor", "unitat"], ["T1", "20.0", "°C"], ["T2", "25.0", "°C"], ["T3", "26.0", "°C"]]
    print(resultat)
"""


# Exercici 3 - Intermedi - Anada i tornada
# Implementa desar_lectures(ruta, lectures) i recuperar_lectures(ruta).
# Fes servir DictWriter/DictReader i la capçalera sensor,valor,unitat.
# Les entrades són diccionaris vàlids i els valors recuperats han de ser float.
# La llista següent s'ha de recuperar igual, incloent-hi la coma del nom.
# Una llista buida s'ha de recuperar com [], amb capçalera al fitxer.

"""
# Primer de tot importarem el mòdul csv i prepararem un exemple per fer-lo servir.
import csv

lectures_amb_coma = [
    {"sensor": "Sala, nord", "valor": 19.5, "unitat": "°C"},
]

def desar_lectures(ruta, lectures):

    # Obrim (o creem) el fitxer en mode escriptura amb "w"
    with open(ruta, mode="w", newline="", encoding="utf-8") as fitxer:
        # Crarem un escritori de diccionaris i definirem l'ordre exacte de les columnes
        escriptor = csv.DictWriter(fitxer, fieldnames=["sensor", "valor", "unitat"])
        # Escriurem la primera línia del fitxer amb els noms de les columnes
        escriptor.writeheader()
        # Escriurem totes les files de la llista "lectures".
        escriptor.writerows(lectures)

        
def recuperar_lectures(ruta):
    # Crearem una llista buida on anirem guardant els diccionaris.
    resultat = []

    # Obrirem el fitxer existen en mode lecture amb "r"
    with open(ruta, mode="r", newline="", encoding="utf-8") as fitxer:
        # Crearem un lectore de diccionaris.
        # Fa servir automaticament la primera fila del CSV com les claus de cada diccionari.
        lector = csv.DictReader(fitxer)
        # Farem servir un bucle per reccore el fitxer fila per fila.
        for fila in lector:
            # Convertim el camp "valor" a decimal (float) per a que torni a ser exacte
            # al que teniam guardat anteriorment
            fila["valor"] = float(fila["valor"])
            # Afegim el diccionari modificat a la nostra llista de resultats.
            resultat.append(fila)
        
        # Retornem la llista completa.
        return resultat

# Definim la ruta del fitxer en una variable per no equivocarnos al escriure-la
ruta = "lectures_prova.csv"

# Guardem les dades en el disc.
des = desar_lectures(ruta, lectures_amb_coma)

# Llegim el fitxer desde el disc i guardem la llista que ens retorna en la varible lec.
lec = recuperar_lectures(ruta)

# Mostrem el resultat obtingut.
print("Recuperat: ", lec)
print("És idèntic a l'original?: ", lec == lectures_amb_coma)
"""

# Exercici 4 - Repte opcional - Capçalera incorrecta
# Implementa llegir_amb_capcalera_validada(ruta).
# Exigeix exactament sensor,valor,unitat en aquest ordre.
# Si falta la capçalera o és diferent, genera ValueError.
# Amb capçalera correcta, retorna una llista de diccionaris amb valor float.
# Per simplificar, les files posteriors a la capçalera són completes i vàlides.
# Entrada "nom,valor\nT1,20\n" genera ValueError.
# Entrada "sensor,valor,unitat\n" retorna []. Fitxer buit genera ValueError.
capcalera_incorrecta = "nom,valor\nT1,20\n"