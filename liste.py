# Création d'une liste vide
ma_liste = []

# Définir le nombre d'éléments à ajouter
n = int(input("Combien d'éléments voulez-vous ajouter ? "))

# Boucle pour ajouter les éléments
for _ in range(n):
    element = input("Entrez un élément : ")
    ma_liste.append(element)

# Afficher la liste finale
print("Liste finale :", ma_liste)
