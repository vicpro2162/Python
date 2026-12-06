# Programme de résolution d'une équation du second degré
import cmath

# Entrée des coefficients
print('Entrez la valeur de a:')
a = int(input())
print('Entrez la valeur de b:')
b = int(input())
print('Entrez la valeur de c:')
c = int(input())

# Vérification si ce n'est pas une équation du second degré
if a == 0:
    print("Ce n'est pas une équation du second degré.")
else:
    # Création de l'équation en format lisible
    equation = f"{a}x² " + (f"+ {b}x " if b > 0 else f"- {abs(b)}x " if b < 0 else "") + (f"+ {c}" if c > 0 else f"- {abs(c)}" if c < 0 else "")
    print(f"L'équation est : {equation}")

    # Fonction pour résoudre l'équation
    def solution(a, b, c):
        D = b**2 - 4*a*c
        if D > 0:  # Deux solutions réelles distinctes
            sol1 = (-b + cmath.sqrt(D).real) / (2*a)
            sol2 = (-b - cmath.sqrt(D).real) / (2*a)
            return round(sol1, 2), round(sol2, 2)
        elif D == 0:  # Une solution réelle
            sol = -b / (2*a)
            return round(sol, 2),
        else:  # Deux solutions complexes
            sol1 = (-b + cmath.sqrt(D)) / (2*a)
            sol2 = (-b - cmath.sqrt(D)) / (2*a)
            return sol1, sol2

    # Résolution et affichage des solutions
    solutions = solution(a, b, c)
    print("Les solutions de votre équation sont :", solutions)
