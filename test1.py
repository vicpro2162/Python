import cmath

print('Entrez la valeur de a:')
a = int(input())
print('Entrez la valeur de b:')
b = int(input())
print('Entrez la valeur de c:')
c = int(input())

if a == 0:
    print("Ce n'est pas une équation du second degré.")
else:
    equation = f"{a}x²" + (f"+{b}x" if b > 0 else f"" if b == 0 else f"{b}x") + (f"+{c}" if c > 0 else f"" if c == 0 else f"{c}")
    print(equation)

def solution(a, b, c):
    D = b**2 - 4*a*c
    if D > 0:
        sol1 = (-b + cmath.sqrt(D)) / (2*a)
        sol2 = (-b - cmath.sqrt(D)) / (2*a)
        return sol1, sol2
    elif D == 0:
        sol = -b / (2*a)
        return sol,
    else:
        sol1 = (-b + cmath.sqrt(D)) / (2*a)
        sol2 = (-b - cmath.sqrt(D)) / (2*a)
        return sol1, sol2

solutions = solution(a, b, c)
print("Les solutions de votre équation sont:", solutions)
