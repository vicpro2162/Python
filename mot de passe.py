import string
import random

def generer_mot_de_passe(longueur):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    mot_de_passe = ''.join(random.choice(caracteres) for _ in range(longueur))
    return mot_de_passe

# Demandez à l'utilisateur la longueur souhaitée du mot de passe
longueur_souhaitee = int(input("Entrez la longueur du mot de passe : "))
mot_de_passe_genere = generer_mot_de_passe(longueur_souhaitee)
print(f"Mot de passe généré : {mot_de_passe_genere}")
