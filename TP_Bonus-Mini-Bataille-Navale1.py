# TP Mini Bataille-Navale
SEPARATEUR, FIN, LIMITE = '_', '=', 80
print("Mini Bataille Navale v0".center(LIMITE, SEPARATEUR))

INIT, MISS, HIT, DIMENSION = '?', '~', 'X', 4 # Constantes du jeu :

# Fonctions Lambda :
separation = lambda nombre=LIMITE: print(SEPARATEUR * LIMITE)
pause = lambda: input((SEPARATEUR * (LIMITE // 2)) + "Appuyer sur 'Entrée' pour continuer…")

# Description des méthodes :
def initialiser_plateau():
    """Initialisation du plateau du jeu."""
    le_plateau = list()
    pass # TODO : Initialiser le plateau du jeu avec la valeur initiale pour chaque case …
    return le_plateau

def coordonnees_navire_a_cacher():
    """Retourne les coordonnées (colonne, ligne) aléatoires, afin de cacher un navire."""
    la_colonne, la_ligne = 0, 0
    pass # TODO : Récupérer des valeurs aléatoires pour cacher un navire …
    return la_colonne, la_ligne


def afficher_plateau(un_plateau):
    """Affichage du plateau du jeu."""
    pass # TODO : Afficher le plateau avec l'état de chaque case …


def saisir_coordonnees():
    """Saisie des coordonnées par l'utilisateur d'un missile,
     sous la forme Colonne et Ligne avant de les retourner."""
    la_colonne, la_ligne = 0, 0
    # TODO : Saisir les coordonnées, et les renvoyer
    return la_colonne, la_ligne


def lancer_missile(une_colonne, une_ligne):
    """Lancement d'un missile aux coordonnées indiquées en paramètre,
     puis retourn Vrai si touché ou Faux sinon."""
    # TODO : Lancer le missile, et retour si raté ou touché
    return False


# Exécution du programme :
print("\nNouvelle partie :")


print((FIN * LIMITE) + "Fin de la partie !")