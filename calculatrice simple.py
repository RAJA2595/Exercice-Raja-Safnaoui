# Demander les deux nombres
a = float(input("Entrez le premier nombre : "))
b = float(input("Entrez le deuxième nombre : "))

# Demander l'opération
op = input("Entrez l'opération (+, -, *, /) : ")

# Calcul
if op == "+":
    print("Résultat :", a + b)
elif op == "-":
    print("Résultat :", a - b)
elif op == "*":
    print("Résultat :", a * b)
elif op == "/":
    if b == 0:
        print("Erreur : division par zéro")
    else:
        print("Résultat :", a / b)
else:
    print("Opération invalide")
    
