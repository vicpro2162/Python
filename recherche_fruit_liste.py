#Programme de recherche de fruits
print("Veuillez entrer le fruit à consulter")
fruits=['Pomme','Banane','Raisin']
demande=input("Entrez le nom d'un fruit").strip()
if demande in fruits:
    print("Nous avons ce fruit dans nos rayons")
else :
    print("Nous n'avons pas ce fruit")