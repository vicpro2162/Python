alphabet = ["a","b","c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

k = int(input("Entrez la clé\n"))
for i in range(len(alphabet)):
    alphabet[i] = alphabet[i] + str(k)
    print(f"{i},{alphabet[i]}")

#quand la clé est fournie, parcourir la liste en utilisant sa valeur (utilisation de pas)