###
# EXERCICIS - JSON
# Fes servir json i fitxers temporals amb codificació UTF-8.
###

import json

# Exercici 1 - Bàsic - Configuració d'un dispositiu
# Implementa desar_configuracio(ruta, configuracio) i llegir_configuracio(ruta)
# amb json.dump i json.load. Fes servir ensure_ascii=False per als accents.
# El diccionari següent s'ha de recuperar igual, incloent-hi True com a bool.
# Cas límit, {} es recupera com {}.
configuracio = {"dispositiu": "Estació UAB", "actiu": True, "periode_s": 5}

def desar_configuracio(ruta, configuracio):
    with open(ruta, "w", encoding="utf-8") as fitxer:
        json.dump(configuracio, fitxer, ensure_ascii=False)

def llegir_configuracio(ruta):
    with open(ruta, "r", encoding="utf-8") as fitxer:
        return json.load(fitxer)

desar_configuracio("config.json", configuracio)
recuperada = llegir_configuracio("config.json")

assert recuperada == configuracio, "La configuració recuperada no coincideix amb l'original."
assert type(recuperada["actiu"]) is bool, "El valor de 'actiu' no és un booleà."
print("Configuració desada i recuperada correctament:", recuperada)

# Exercici 2 - Bàsic - Mitjana d'un històric
# Implementa mitjana_historic(ruta). El JSON conté una llista de diccionaris
# vàlids amb sensor, valor i unitat, tots de temperatura i amb valors finits.
# Retorna la mitjana dels camps valor. Amb aquestes lectures s'espera 21.0.
# Amb [] s'espera None. Prepara el fitxer amb json.dump abans de llegir-lo.
historic = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T1", "valor": 22.0, "unitat": "°C"},
]

def mitjana_historic(ruta):
    with open(ruta, "r", encoding="utf-8") as fitxer:
        dades = json.load(fitxer)
        if not dades:
            return None
        total = sum(item["valor"] for item in dades)
        return total / len(dades)


historic = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T1", "valor": 22.0, "unitat": "°C"},
]
with open("historic.json", "w", encoding="utf-8") as fitxer:
    json.dump(historic, fitxer, ensure_ascii=False)

resultat_mitjana = mitjana_historic("historic.json")
assert resultat_mitjana == 21.0, "La mitjana calculada no és correcta."
print("Mitjana de l'històric calculada correctament:", resultat_mitjana)

# Exercici 3 - Intermedi - Detectar JSON malmès
# Implementa carregar_o_informar(ruta). Retorna les dades si json.load té èxit.
# Si el fitxer falta, imprimeix "Fitxer absent" i retorna None.
# Si el JSON és invàlid, imprimeix "JSON invàlid" i retorna None.
# Casos de prova, fitxer absent, text '{"actiu":' i text '{"actiu": true}'.
# L'últim cas retorna {"actiu": True}. Un JSON null retorna None sense avís.
text_incomplet = '{"actiu":'

def carregar_o_informar(ruta):
    try:
        with open(ruta, "r", encoding="utf-8") as fitxer:
            return json.load(fitxer)
    except FileNotFoundError:
        print("Fitxer absent")
        return None
    except json.JSONDecodeError:
        print("JSON invàlid")
        return None

print("Cas 1: Fitxer absent")
carregar_o_informar("fitxer_inexistent.json")

print("Cas 2: JSON invàlid")
carregar_o_informar("json_invalid.json")

print("Cas 3: JSON vàlid")
carregar_o_informar("json_valid.json")

# Exercici 4 - Repte opcional - Històric de sensors
# Implementa afegir_lectura(ruta, lectura). Si el fitxer falta, parteix de [].
# Si existeix, recupera la llista, afegeix-hi la lectura i desa-la de nou.
# Precondició, fitxer existent amb una llista JSON vàlida i lectures vàlides.
# Després de dues crides, el fitxer ha de contenir aquestes dues lectures
# en el mateix ordre. La tercera crida amb la primera lectura ha d'afegir-la
# de nou. Conserva l'històric anterior. json.JSONDecodeError s'ha de propagar.
# Aquest exercici s'executa en un únic procés i sense escriptors simultanis.
lectures_noves = [
    {"sensor": "H1", "valor": 45.0, "unitat": "%"},
    {"sensor": "H1", "valor": 46.0, "unitat": "%"},
]