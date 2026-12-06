# Bienvenue dans le programme de calcul de l'indice de masse corporelle
print("Veuillez entrer votre nom")
nom = input("")
print("Entrez votre sexe(masculin/féminin): ")
sexe = input("")
def sexe() :
    if sexe  == "masculin" or sexe == "féminin":
        print("Entrez votre age")
age = (input())
#la fonction "part" correspond à la partie du programme qui sera exécutez en fonction de la valeur de la variable "sexe"
def part1():
    print("Entrez votre masse en kg")
    masse = int(input(""))
    print("Entrez votre taille en mètres")
    taille = float(input(""))
    imc = masse / taille**2
    print(imc)
    if imc < 18.5:
        print("Monsieur", nom, "vous êtes en sous-poids")
        print("vous devez avoir une alimentation plus équilibrée")
    elif 18.5 <= imc < 24.9:
        print("Vous avez une masse corporelle normale")
    elif 25<=imc<=29.9:
        print("Monsieur", nom, "vous êtes en surpoids")
        print("vous devez manger moins gras et faire régulièrement du sport")
    else:
        print("Monsieur",nom,"vous êtes en surpoids")
        print("Vous devez limitez les aliments riches en calories comme les pâtisseries, les sucreries, les boissons sucrées et alcoolisées et plutôt préférez les viandes maigres comme le poulet sans peau, le veau et les produits laitiers faibles en gras comme le yaourt nature ou le fromage blanc")

def part2():
    print("Entrez votre masse en kg")
    masse = int(input(""))
    print("Entrez votre taille en mètres")
    taille= float(input(""))
    imc = masse / taille**2
    print(imc)
    if imc < 18.5:
        print("Madame", nom, "vous êtes en sous-poids")
        print("vous devez avoir une alimentation plus équilibrée")
    elif 18.5 <= imc <= 24.9:
        print("Vous avez une masse corporelle normale")
    elif 25<=imc<=29.9:
        print("Madame", nom, "vous êtes en surpoids")
        print("vous devez manger moins gras et faire régulièrement du sport")
    else:
        print("Monsieur",nom,"vous êtes en surpoids")
        print("Vous devez limitez les aliments riches en calories comme les pâtisseries, les sucreries, les boissons sucrées et alcoolisées et plutôt préférez les viandes maigres comme le poulet sans peau, le veau et les produits laitiers faibles en gras comme le yaourt nature ou le fromage blanc")

def part3() :
    print("Entrez votre masse en kg")
    masse = int(input(""))
    print("Entrez votre taille en mètres")
    taille= float(input(""))
    imc = masse / taille**2
    print(imc)
    if imc<14 :
        print("Monsieur",nom,"vous êtes en sous-poids")
        print("vous devez avoir une alimentation plus équilibrée")
    elif 14<=imc<=20:
        print("Monsieur",nom,"vous avez une masse corporelle normale")
    elif 20<=imc<=22:
        print("Monsieur",nom,"vous êtes en surpoids")
        print("vous devez manger moins gras et faire régulièrement du sport")
    else:
        print("Monsieur",nom,"vous êtes obèse")
        print("Vous devez limitez les aliments riches en calories comme les pâtisseries, les sucreries, les boissons sucrées et alcoolisées et plutôt préférez les viandes maigres comme le poulet sans peau, le veau et les produits laitiers faibles en gras comme le yaourt nature ou le fromage blanc")

def part4() :
    print("Entrez votre masse en kg")
    masse = int(input(""))
    print("Entrez votre taille en mètres")
    taille= float(input(""))
    imc = masse / taille**2
    print(imc)
    if imc<14 :
        print("Madame",nom,"vous êtes en sous-poids")
        print("vous devez avoir une alimentation plus équilibrée")
    elif 14<=imc<=20:
        print("Madame",nom,"vous avez une masse corporelle normale")
    elif 20<=imc<=22:
        print("Madame",nom,"vous êtes en surpoids")
        print("vous devez manger moins gras et faire régulièrement du sport")
    else:
        print("Madame",nom,"vous êtes obèse")
        print("Vous devez limitez les aliments riches en calories comme les pâtisseries, les sucreries, les boissons sucrées et alcoolisées et plutôt préférez les viandes maigres comme le poulet sans peau, le veau et les produits laitiers faibles en gras comme le yaourt nature ou le fromage blanc")


# Appeler la fonction appropriée en fonction du sexe
if sexe == "masculin" and age > 19:
    part1()
elif sexe == "féminin" and age> 19:
    part2()
elif sexe=="masculin" and 2<=age<=19:
    part3()
elif sexe=="féminin" and 2<=age<=19:
    part4()
else:
    print("Sexe non reconnu.Veuillez entrer 'masculin' ou 'féminin'.")

