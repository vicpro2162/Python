#bienvenue dans le programme de calcul d'age
print("Veuillez entrer votre nom")
nom=input()
print("Entrez la première lettre de votre sexe en minuscule. ")
#La variable sexe enregistre le sexe de l'utilisateur
sexe=input()
print("Entrez votre année de naissance")
#La variable "a" enregistre la date de naissance saisie par l'utilisateur
a=int(input(""))
#La variable "age" enregistre le calcul de l'âge de l'utilisateur
age=2024-a
if sexe== "m" and age>=18:
     print("Monsieur",nom,"vous êtes majeure")
elif sexe == "m" and age <18 :
     print("Monsieur",nom,"vous êtes mineure")
elif age>= 18 and sexe == "f":
     print ("Madme",nom,"Vous êtes majeure")
else :
     print("Madame",nom,"vous êtes mineure")