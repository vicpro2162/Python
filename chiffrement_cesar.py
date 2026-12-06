#Script permettant de décoder un message crypté avec le chiffrement de césar
#Etapes d'écriture du script
#1.Saisie et enregistrement du message
#2.Section du message en éléments d'une liste
#3.Création d'une boucle qui relance à chaque fois le script jusqu'a ce que l'on y mette fin
#4.Création d'une fonction qui permet de faire le choix de l'opération à effectuée (Cryptage ou décryptage)
#5.Gestion de la fonction grâce aux structures conditionnelles/alternatives
# 
# 
# 
# ###

#Encodage
input_message = input('Entre  le message à encoder: \n')
k = int(input('Entrez la clé de cryptage: \n')).trim()
output_message = input_message.split()
print(output_message)

#Decodage
input_message = input('Entre  le message à encoder: \n')
k = int(input('Entrez la clé de cryptage: \n'))
output_message = input_message.split()
print(output_message)