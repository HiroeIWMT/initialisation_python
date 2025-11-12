# TP : Palindromes
print("Palindromes v4".center(80, '_'))

def normalisation(une_chaine):
    normalisee = une_chaine.strip().lower()
    transformation = str.maketrans(
        "àäâéèëêïîöôùüûÿŷç", # Caractère à modifier
        "aaaeeeeiioouuuyyc", # Caractères à remplacer
        "(&#~-_.…?,;:!) '\"\t\n") # Caractères à supprimer (à compléter en fonction)
    normalisee = normalisee.translate(transformation)
    ligatures = str.maketrans({'æ':"ae", 'œ':"oe"})
    normalisee = normalisee.translate(ligatures).lower()
    return normalisee

def est_palindrome_v1(une_phrase):
    une_phrase = une_phrase.lower()
    longueur = len(une_phrase)
    for i in range(longueur):
        if une_phrase[i] != une_phrase[longueur - i - 1]: return False
    return True

def est_palindrome_v2(une_phrase):
    une_phrase = une_phrase.lower().replace(' ','')
    for i in range(len(une_phrase) // 2):
        if une_phrase[i] != une_phrase[-1 * i - 1]: return False
    return True

def est_palindrome_v3(une_phrase):
    une_phrase = normalisation(une_phrase)
    for i in range(len(une_phrase) // 2):
        if une_phrase[i] != une_phrase[~i]: return False
    return True

def est_palindrome_v4(une_phrase):
    une_phrase = normalisation(une_phrase)
    return une_phrase == une_phrase[::-1]

liste_fonctions = {1:est_palindrome_v1, 2:est_palindrome_v2, 3:est_palindrome_v3, 4:est_palindrome_v4}
liste_palindromes = ("Laval", "Radar",
    "Esope reste ici et se repose",
    "La mère Gide digère mal",
    "Eh ! ça va, la vache ?",
    "Engage le jeu que je le gagne !",
    "L'âme sœur, elle, rue, ose mal",
    "Tu l'as trop écrasé, César, ce Port-Salut",
    )
# est_palindrome = liste_fonctions[int(input("Quelle version ({}) ? ".format(liste_fonctions.keys())))]
for num_version, est_palindrome in liste_fonctions.items():
    print("\nPalindrome Version :", num_version)
    print("Est-ce que les phrases ci-dessous sont des palindromes ?")
    print((PATTERN := "{} - \"{}\" => {}").format(0, UNE_PHRASE := "C'est quoi ce truc…", est_palindrome(UNE_PHRASE)))
    for numero, un_palindrome in enumerate(liste_palindromes):
        print(PATTERN.format(numero + 1, un_palindrome, est_palindrome(un_palindrome)))

print(('_' * 60) + "Fin du programme")