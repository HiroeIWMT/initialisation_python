# TP Mini Bataille-Navale
SEPARATEUR, FIN, LIMITE = '_', '=', 80
print("Mini Bataille Navale v2".center(LIMITE, SEPARATEUR))

INIT, MISS, HIT, DIMENSION = '?', '~', 'X', 4 # Constantes du jeu :

# Fonctions Lambda :
separation = lambda nombre=LIMITE: print(SEPARATEUR * LIMITE)
pause = lambda: input((SEPARATEUR * (LIMITE // 2)) + "Appuyer sur 'Entrée' pour continuer…")


# Description des méthodes :
def initialiser_plateau():
    """Initialisation du plateau du jeu."""
    le_plateau = list()
    for i in range(DIMENSION):
        le_plateau.append(list(DIMENSION * INIT)) # Initialisation du plateau avec des colonnes type par lignes
    return le_plateau

from random import randrange

def coordonnees_navire_a_cacher():
    """Retourne les coordonnées (colonne, ligne) aléatoires, afin de cacher un navire."""
    nb_aleatoire = lambda: 1 + randrange(DIMENSION) # Soit un nombre entier compris entre 1 et 4
    return nb_aleatoire(), nb_aleatoire()


def afficher_plateau(un_plateau):
    """Affichage du plateau du jeu."""
    print("\nZone de bataille :")
    print(SEPA_HORIZONTALE := "\t{0}{1}{0}".format('•', '·' * (2 * len(un_plateau[0]) + 1)))
    for ligne in un_plateau: # Parcours de la liste des lignes du plateau
        ligne_plateau = ""
        for cellule in ligne: # Parcours de la liste correspondant aux colonnes d'une ligne
            ligne_plateau += "{} ".format(cellule)
        print("\t{0} {1} {0}".format(':', ligne_plateau + '\b'))
    print(SEPA_HORIZONTALE)


def saisir_coordonnees(un_plateau):
    """Saisie des coordonnées par l'utilisateur d'un missile,
     sous la forme Colonne et Ligne avant de les retourner."""
    print("Tir de missile :")
    # Dans notre cas, les deux termes colonne et ligne sont féminins
    la_colonne = int(input((PATTERN := " • Quelle {} ({} max.)? ").format('colonne', len(un_plateau[0]))))
    la_ligne = int(input(PATTERN.format('ligne', len(un_plateau))))
    return la_colonne, la_ligne

afficher_coordonnees = lambda un_sujet, une_colonne, une_ligne: print(" • Coordonnées {} (col.:ligne) = {}:{}".format(un_sujet, une_colonne, une_ligne))

def lancer_missile(une_colonne, une_ligne):
    """Lancement d'un missile aux coordonnées indiquées en paramètre,
     puis retourn Vrai si touché ou Faux sinon."""
    impact = (une_colonne == navire_colonne) and (une_ligne == navire_ligne)
    # Les coordonnées sont redéfinies en fonction des indices (ou index) des listes
    une_colonne -= 1
    une_ligne -= 1
    if impact:
        plateau_bataille[une_ligne][une_colonne] = HIT
    else:
        plateau_bataille[une_ligne][une_colonne] = MISS
    return impact

# Exécution du programme :
print("\nNouvelle partie…")
plateau_bataille = initialiser_plateau()
print("plateau_bataille =", plateau_bataille)
separation()

navire_colonne, navire_ligne = coordonnees_navire_a_cacher()
afficher_coordonnees("navire", navire_colonne, navire_ligne)

navire_est_touche = False
while not navire_est_touche:
    afficher_plateau(plateau_bataille)

    missile_colonne, missile_ligne = saisir_coordonnees(plateau_bataille)
    afficher_coordonnees("missile", missile_colonne, missile_ligne)

    if navire_est_touche := lancer_missile(missile_colonne, missile_ligne):
        resultat = "Touché/coulé !".upper()
        afficher_plateau(plateau_bataille)
    else:
        resultat = "Plouf : raté…"
    print(" => {}".format(resultat))

print((FIN * LIMITE) + "Fin de la partie !")