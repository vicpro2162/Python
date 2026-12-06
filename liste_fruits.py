
def menu():
    print("Menu\n----------\n1.Afficher la liste\n2.Ajouter un élément\n3.Supprimer un élément\n4.Retour au menu")
    option = int(input())
    return option

while option != 0:
    menu()


option = 4
liste = []

def afficher_liste(liste):
    if not liste:
        print("La liste est vide.")
    else:
        print("Liste des fruits :")
        for fruit in liste:
            print(fruit)