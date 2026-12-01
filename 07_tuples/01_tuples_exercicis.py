# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.

ciutats = ("Barcelona", "Madrid", "València", "Sevilla", "Bilbao")
print("Segona ciutat:", ciutats[1])
print("Penultima ciutat:", ciutats[-2])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.

numeros = (1, 3, 4, 3, 5, 3, 6, 3)
total = numeros.count(3)
print("El número 3 apareix", total, "vegades a la tupla.")

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.

def ordenar_tupla(tupla):
    return tuple(sorted(tupla))

numeros_desordenats = (5, 2, 9, 1, 5, 6)
numeros_ordenats = ordenar_tupla(numeros_desordenats)
print("Tupla original:", numeros_desordenats)
print("Tupla ordenada:", numeros_ordenats)