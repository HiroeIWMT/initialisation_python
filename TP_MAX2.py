# Fonction n°2 : renvoi 3 valeurs résultantes ci-dessous en fonction
# 0 si les valeurs sont égales,
# 1 si la première est la plus grande,
# -1 sinon (si l'autre est la plus grande)
def compare(un_nombre, autre_nombre):
    resultat = 0
    if un_nombre > autre_nombre:
        resultat = 1
    elif un_nombre < autre_nombre:
        resultat = -1
    else:
        resultat = 0
    return resultat
# Instructions pour tester la fonction n°2 :
print(" - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
print("Test de la fonction 'compare(un_nombre, autre_nombre)' :")
print(" • Entre", (n1 := 123), "et", (n2 := 456),
      ": le résultat obtenu est", compare(n1, n2), ".")
print(" • Entre", (n1 := 987), "et", (n2 := 852),
      ": le résultat obtenu est", compare(n1, n2), ".")
print(" • Entre", (n1 := 7.53648), "et", (n2 := 7.53645),
      ": le résultat obtenu est", compare(n1, n2), ".")
print(" • Entre", (n1 := 3/2), "et", (n2 := 1.5),
      ": le résultat obtenu est", compare(n1, n2), ".")
# Fonction Lambda pour récupérer un numérique
# Equivalent à => def input_numerique(message): return float(input(message + " : "))
def input_numerique(message): return float(input(message + " : "))