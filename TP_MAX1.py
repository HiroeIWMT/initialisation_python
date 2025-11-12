# TP05 - Max et Compare
print("____Max et Compare____")
# Fonction n°1 : renvoi la plus grande des deux valeurs
def max(un_nombre, autre_nombre):
    resultat = 0
    if un_nombre > autre_nombre:
        resultat = un_nombre
    else:
        resultat = autre_nombre
    return resultat
# Instructions pour tester la fonction n°1 :
print(" - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
print("Test de la fonction 'max(un_nombre, autre_nombre)' :")
print(" • Entre", (n1 := 123), "et", (n2 := 456), ": c'est",
      max(n1, n2), "la plus grande des deux valeurs.")
print(" • Entre", (n1 := 987), "et", (n2 := 852), ": c'est",
      max(n1, n2), "la plus grande des deux valeurs.")
print(" • Entre", (n1 := 7.53648), "et", (n2 := 7.53645),
      ": c'est", max(n1, n2), "la plus grande des deux valeurs.")
print(" • Entre", (n1 := 3/2), "et", (n2 := 1.5), ": c'est",
      max(n1, n2), "la plus grande des deux valeurs.")