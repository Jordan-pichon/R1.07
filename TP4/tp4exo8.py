dico = {"firstname" : "Jordan",
        "name" : "Pichon",
        "promo" : 12,
        "group" : 8
}

dico2 = {"firstname" : "quentin",
        "name" : "Mathias",
        "promo" : 12,
        "group" : 8
}

binome = {1 : dico,
          2 : dico2
}

print(f"Votre nom est {dico['name']} et votre prenom est {dico['firstname']}, vous faite partie de la promo {dico['promo']} et du groupe {dico['group']}")

print("Les cles du dictionnaire sont :")
for key in dico.keys():
    print(key)
print("Les valeurs du dictionnaire sont :")
for value in dico.values():
    print(value)
print("Les tuplets du dictionnaire sont :")
for tuple in dico.items():
    print(tuple)

print("Les etudiant formants le binome sont :")
for dict in binome.values():
    print(f"    - L'etudiant {dict['firstname']} {dict['name']} du groupe {dict['promo']}{dict['group']}")