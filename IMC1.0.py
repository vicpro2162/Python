#Bienvenue dans le programme de calcul de l'indice de masse corporelle 
print("Entrez votre masse en kg")
masse=int(input())
print("Entrez votre taille en mètres")
taille=float(input(""))
imc=masse/taille**2
imc=float(imc) 
print (imc)
if imc <18.5:
            print("vous êtes en sous-poids")
            print("vous devez avoir une alimentation plus équilibrée ")
elif 18.5<imc<24.9 :
                print("Vous avez une masse corporelle normale")
else :
            print ("vous êtes en surpoids")
            print("vous devez mangez moins gras et faire régulièrement du sport") 