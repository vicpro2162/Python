# Bienvenue dans le programme de calcul de l'indice de masse corporelle
print("Veuillez entrer votre nom")
nom = input("")

print("Entrez votre sexe, par exemple si vous êtes un homme entrez masculin et si vous êtes une femme entrez féminin")
sexe = input()

def part1():
    print("Entrez votre masse en kg")
    a = int(input(""))
    print("Entrez votre taille en mètres")
    b = float(input(""))
    c = a / b**2
    print(c)
    if c < 18.5:
        print("Monsieur", nom, "vous êtes en sous-poids")
        print("vous devez avoir une alimentation plus équilibrée")
    elif 18.5 <= c < 24.9:
        print("Vous avez une masse corporelle normale")
    else:
        print("Monsieur", nom, "vous êtes en surpoids")
        print("vous devez manger moins gras et faire régulièrement du sport")

def part2():
    print("Entrez votre masse en kg")
    a = int(input(""))
    print("Entrez votre taille en mètres")
    b = float(input(""))
    c = a / b**2
    print(c)
    if c < 18.5:
        print("Madame", nom, "vous êtes en sous-poids")
        print("vous devez avoir une alimentation plus équilibrée")
    elif 18.5 <= c < 24.9:
        print("Vous avez une masse corporelle normale")
    else:
        print("Madame", nom, "vous êtes en surpoids")
        print("vous devez manger moins gras et faire régulièrement du sport")

# Appeler la fonction appropriée en fonction du sexe
if sexe == "masculin":
    part1()
elif sexe == "féminin":
    part2()
else:
    print("Sexe non reconnu. Veuillez entrer 'masculin' ou 'féminin'.")
