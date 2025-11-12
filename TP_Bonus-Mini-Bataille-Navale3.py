# TP Mini Bataille-Navale
SEPARATEUR, FIN, LIMITE = '_', '=', 80
print("Mini Bataille Navale v3".center(LIMITE, SEPARATEUR))

INIT, MISS, HIT, DIMENSION_DEFAUT = '?', '~', 'X', 4 # Constantes du jeu :
AXE_LETTRES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Fonctions Lambda :
separation = lambda nombre=LIMITE: print(SEPARATEUR * LIMITE)
pause = lambda: input((SEPARATEUR * (LIMITE // 2)) + "Appuyer sur 'Entrée' pour continuer…")
saisir_numerique = lambda question="\n\t• Saisir un numérique", valeur_defaut=0: int(float(input("{} ".format(question)) or valeur_defaut))

# Description des méthodes :
def initialiser_plateau(largeur=DIMENSION_DEFAUT, hauteur=DIMENSION_DEFAUT, valeur_defaut=INIT):
    """Initialisation du plateau du jeu."""
    le_plateau = [[valeur_defaut] * largeur for i in range(hauteur)]
    return le_plateau


from random import randrange
def coordonnees_navire_a_cacher(un_plateau):
    """Retourne les coordonnées (colonne, ligne) aléatoires, afin de cacher un navire."""
    return 1 + randrange(len(un_plateau[0])), 1 + randrange(len(un_plateau))

def afficher_plateau(un_plateau):
    """Affichage du plateau du jeu."""
    print("\nZone de bataille :")
    largeur_plateau = len(un_plateau[0])
    print("\t {0} {1} {0}".format(CORNER := '•', ' '.join(list(AXE_LETTRES[:largeur_plateau]))))
    for numero, ligne in enumerate(un_plateau) : # Parcours de la liste des lignes du plateau
        print("\t{0} {1} {2}".format(str(numero + 1).rjust(2), ' '.join(ligne), ':'))
    print("\t {0} {1}{0}".format(CORNER, '·' * (2 * largeur_plateau)))


def saisir_coordonnees(un_plateau):
    """Saisie des coordonnées par l'utilisateur d'un missile,
     sous la forme Colonne et Ligne avant de les retourner."""
    print("Tir de missile :")
    les_coordonnees = input(" • Coordonnées ({}{} max.) ? ".format(AXE_LETTRES[len(un_plateau[0])-1], len(un_plateau))).strip().upper()
    la_colonne = AXE_LETTRES.index(les_coordonnees[0]) + 1
    la_ligne = int(les_coordonnees[1:])
    return la_colonne, la_ligne

afficher_coordonnees = lambda un_sujet, une_colonne, une_ligne: print(" • Coordonnées du {} (col./ligne) = {}{}".format(un_sujet, AXE_LETTRES[une_colonne - 1], une_ligne))

def lancer_missile(une_colonne, une_ligne):
    """Lancement d'un missile aux coordonnées indiquées en paramètre,
     puis retourn Vrai si touché ou Faux sinon."""
    impact = (une_colonne == navire_colonne) and (une_ligne == navire_ligne)
    # Les coordonnées sont redéfinies en fonction des indices (ou index) des listes
    plateau_bataille[une_ligne - 1][une_colonne - 1] = (MISS, HIT)[impact]
    return impact

# Exécution du programme :
print("\nDéfinition des dimensions du plateau de jeu (largeur maxi. = 26) :")
nb_partie = 0
largeur = saisir_numerique(" • Quelle largeur ({} par défaut) ?".format(DIMENSION_DEFAUT), DIMENSION_DEFAUT)
hauteur = saisir_numerique(" • Quelle hauteur ou vide si même que la largeur ({}) ?".format(largeur), largeur)

NEGATIF = "N"
continuer = str(True)
while continuer.strip().upper()[0] != NEGATIF:
    separation()
    nb_partie =+ 1
    print("\nPartie n°{}".format(nb_partie))
    nb_missiles = 0 # Réinitialisation du nombre de missiles pour la partie
    plateau_bataille = initialiser_plateau(largeur, hauteur)
    separation()

    navire_colonne, navire_ligne = coordonnees_navire_a_cacher(plateau_bataille)
    if nb_partie == 1:
        afficher_coordonnees("navire caché", navire_colonne, navire_ligne)

    navire_est_touche = False
    while not navire_est_touche:
        afficher_plateau(plateau_bataille)

        missile_colonne, missile_ligne = saisir_coordonnees(plateau_bataille)
        nb_missiles += 1
        afficher_coordonnees("missile n°" + str(nb_missiles), missile_colonne, missile_ligne)

        if navire_est_touche := lancer_missile(missile_colonne, missile_ligne):
            resultat = "Touché/coulé !".upper()
            afficher_plateau(plateau_bataille)
        else:
            resultat = "Plouf : raté…"
        print(" => {}".format(resultat))

    pause()
    continuer = input(" • Voulez-vous 'Oui' ou 'Non' faire une autre partie ? (négatif par défaut) ") or NEGATIF

print((FIN * LIMITE) + "Fin du jeu.")