nMax = 10
v1 = []
v2 = []
n=int(input("Entrez la taille effective des vecteurs :" ))
while n < 1 or n > 10:
    print("Resaisissez une valeur comprise entre 1 et {nMax} ? ")
    n = int(input("Erreur. Entrez la taille effective des vecteurs entre 1 et {nMax}  :"))
print("Saisie du premier vecteur :")
for i in range (n):
    val = int(input(f"v1[{i}] = "))
    v1.append(val)

print("Saisie du deuxieme vecteur :")
for i in range (n):
    val = int(input(f"v2[{i}] = "))
    v2.append(val)

produit_scalaire=0.0
for i in range (n):
    produit_scalaire = produit_scalaire + v1[i]*v2[i]

print(f"Le produit scalaire de v1 par v2 vaut {produit_scalaire}")