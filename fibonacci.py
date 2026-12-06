#Suite de Fibonacci
pr_nbre = 0
temp = pr_nbre + 1
i = 0

while temp < 11:
    i = i + 1
    print("Le nombre" ,i , " de la suite de Fibonacci est:")
    print(temp)
    pr_nbre, temp = temp, pr_nbre + temp
print("Fin de la suite de Fibonacci.")
    

