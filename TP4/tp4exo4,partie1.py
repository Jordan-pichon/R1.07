L1 = [2, 7, 5, 6, 7, 1, 6, 2, 1, 7, 6]


liste_val = []
liste_occ = []
for nb in L1:
    count = 0
    if nb not in liste_val:
        liste_val.append(nb)
        for nb2 in L1:
            if nb2 == nb:
                count += 1
        liste_occ.append(count)

val = -1
nb_occ = -1

for i in range(len(liste_val)):
    if liste_occ[i] > nb_occ:
        nb_occ = liste_occ[i]
        val = liste_val[i]

print(f"Le nombre le plus frequent dans la liste est la : {val} ({nb_occ} x)")
