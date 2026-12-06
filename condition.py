#Conditions (if, elif, else)
#Objectif : Savoir utiliser les structures #conditionnelles.
#- 1. Demande à l'utilisateur de saisir une note sur 20.
#- 2. Affiche une appréciation selon la note :
#-    - note< 10 : 'Insuffisant'
#-    - note 10-12 : 'Passable'
#-    - note 12-15 : 'Assez bien'
#-    - note 15-18 : 'Bien'
#-    - note > 18 : 'Excellent'
while True:
    try:
        note = int(input("Veuillez entrer une note comprise entre 0 et 20 : "))
        if note < 0 or note > 20:
            print("Erreur : la note doit être entre 0 et 20.")
            continue

        if note < 10:
            print("Insuffisant")
        elif note <= 12:
            print("Passable")
        elif note <= 15:
            print("Assez bien")
        elif note <= 18:
            print("Bien")
        else:
            print("Excellent")
        break
    except ValueError:
        print("Erreur : veuillez entrer un nombre entier.")
