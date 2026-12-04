liste = [2, 7, 5, 6, 7, 1, 6, 2, 1, 7]
frequences = {}

for x in liste:
  if x in frequences:
      frequences[x] = frequences[x] + 1
  else:

    frequences[x] = 1

max_freq = 0
element_frequent = liste[0]

for x in liste:
  if frequences[x] > max_freq:
    max_freq = frequences[x]
    element_frequent = x

print(f"Le nombre le plus fréquent dans la liste est le : {element_frequent}, "
      f"{max_freq}x "
      )