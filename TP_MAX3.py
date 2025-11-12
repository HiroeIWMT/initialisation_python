# Fonction n°2 : Compare
def compare(a, b):
    if a == b:
        return 0
    elif a > b:
        return 1
    else:
        return -1


# Fonction n°3 : Permet de tester les fonctions n°1 et n°2
def tester_max_compare():
    print(" - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")

    # input_numerique() がないので input() と float() を使用
    while True:
        try:
            premiere_valeur = float(input(" - Entrer une première valeur: "))
            break
        except ValueError:
            print("Erreur ! Veuillez entrer un nombre valide.")

    while True:
        try:
            seconde_valeur = float(input(" - Entrer une seconde valeur: "))
            break
        except ValueError:
            print("Erreur ! Veuillez entrer un nombre valide.")

    # Test de la fonction n°1 max()
    print("'max()' => La valeur la plus grande entre", premiere_valeur, "et", seconde_valeur, "est",
          max(premiere_valeur, seconde_valeur))

    # Test de la fonction n°2 compare()
    comparaison = compare(premiere_valeur, seconde_valeur)
    if comparaison == 0:
        texte_comparaison = "Les deux valeurs sont égales."
    elif comparaison > 0:
        texte_comparaison = "La première valeur est supérieure à la seconde."
    else:
        texte_comparaison = "La seconde valeur est supérieure à la première."
    print("'compare()' =>", texte_comparaison)


# Instructions pour tester la fonction n°3 :
print("_____________Test de la fonction 'tester_max_compare()'_____________")
tester_max_compare()
print("_________________________Fin du programme")
