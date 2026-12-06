#Objectif : Apprendre à interagir avec l'utilisateur.
#- 1. Demande à l'utilisateur de saisir son prénom et son âge.
#- 2. Affiche un message personnalisé : 'Bonjour [prénom], tu as [âge] ans.

print("Veuillez entrez votre nom puis votre âge")
prenom = input("Nom:")
prenom = prenom.strip().capitalize()

while True:
    if prenom.isalpha():
        print("Prenom enregistré !")
        break
    else:
        print("Erreur! Veuillez entrer un prénom valide.")
        prenom = input("Prenom:")
age = (input("Age:"))

while True:
    if age.isdigit():
        print("Age enregistré ! ")
        break
    else:
        print("Erreur! Veuillez entrez un age valide")
        age = (input("Age:"))
print("Bonjour,",prenom,"tu as",age,"ans")
