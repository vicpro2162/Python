#Ce programme donnera à l'utilisateur, la possibilité de pouvoir ajouter ou supprimer des éléments d'une liste de fruits vide au départ
choix=["1:Afficher le contenu de la liste","2:Ajouter un fruit à la liste","3:Supprimer un fruit de la liste","4:Quitter"]
fruits=[]
print(choix)
option=int(input("Veuillez valider votre choix en entrant le numéro correspondant"))
if option==1:
    print("fruits=",fruits)
elif option==2:
    fruit=input("Entrez le nom du fruit à ajouter")
    fruits.append(fruit)
elif option==3:
  fruit=input("Entrez le nom du fruit à supprimer")
  fruits.remove(fruit)
elif option==4:
    print("Au revoir")
else:
    print("Valeur non valide, vérifier votre choix")


