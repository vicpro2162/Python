liste = []
n = int(input("Combien d'éléments voulez-vous ajoutez à votre liste ?"))
for _ in range(n):
    elements = (input("Entrez  l'élément:"))
    liste.append(elements)
    for elements in liste:
        if elements < 0:
            min.append(elements)
        elif elements>0:
            max.append(elements)

def min():
    minls=[]
lmin=0
#if lmin>elements: