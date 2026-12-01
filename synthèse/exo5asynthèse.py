etudiants = [
 {
  "numero": "e26145",
  "nom": "WEBER",
  "prenom": "Sophie",
  "groupe": "RT13",
  "moyenne": 14.5
 },
 {
  "numero": "e26218",
  "nom": "BENALI",
  "prenom": "Yanis",
  "groupe": "RT12",
  "moyenne": 12.8
 },
 {
  "numero": "e26308",
  "nom": "KOLENKO",
  "prenom": "Anna",
  "groupe": "RT11",
  "moyenne": 16.2
 }
]

print(etudiants)
print(type(etudiants))
print(etudiants[1])
print(type(etudiants[1]))

dico_2 = etudiants[1]
print(type(dico_2))
print(dico_2["nom"])

print(etudiants[1]['nom'])
