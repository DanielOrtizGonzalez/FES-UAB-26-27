###
# EXERCICIS (diccionaris)
###

# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.

nom = input("Introdueix el nom de l'estudiant: ")
edat = int(input("Introdueix l'edat de l'estudiant: "))
assignatures = input("Introdueix tres assignatures separades per comes: ").split(",")
estudiant = {
    "nom": nom,
    "edat": edat,
    "assignatures": assignatures
}
print(estudiant)

# Exercici 2: Accedir i modificar
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.

print("Segona assignatura:", estudiant["assignatures"][1])
nova_edat = int(input("Introdueix la nova edat de l'estudiant: "))
estudiant["edat"] = nova_edat

# Exercici 3: Afegir i eliminar
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.

grau = input("Introdueix el grau de l'estudiant: ")
estudiant["grau"] = grau
del estudiant["edat"]

# Exercici 4: Comprovar claus
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.

print("Existeix la clau 'nom'?", "nom" in estudiant)
print("Existeix la clau 'email'?", "email" in estudiant)

# Exercici 5: Recórrer un diccionari
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".

for clau, valor in estudiant.items():
    print(f"{clau}: {valor}")

# Exercici 6: Comptar paraules
# Donada la llista de paraules:
# paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.

paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
comptador_paraules = {}
for paraula in paraules:
    if paraula in comptador_paraules:
        comptador_paraules[paraula] += 1
    else:
        comptador_paraules[paraula] = 1
print(comptador_paraules)