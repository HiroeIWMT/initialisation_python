# TP : Palindromes
print("Palindromes v2".center(80, '_'))

def normalisation(une_chaine):
    """Permet de supprimer tous les caractères accentués."""
    normalisee = une_chaine.strip().lower() # Mise en minuscule
    # Gestion des caractères accentués et signe de ponctuations
    table_accents_et_ponctuations = str.maketrans(
        "àäâéèëêïîöôùüûÿŷç", # Caractère à modifier
        "aaaeeeeiioouuuyyc", # Caractères à remplacer
        "(&#~-_.?,;:!) '\"\t\n") # Caractères à supprimer (à compléter en fonction)
    normalisee = normalisee.translate(table_accents_et_ponctuations)
    return normalisee

def est_palindrome(une_phrase):
    une_phrase = normalisation(une_phrase)
    for i in range(len(une_phrase) // 2):
        if une_phrase[i] != une_phrase[-1 * i - 1]: return False
    return True

liste_palindromes = ("Laval", "Radar",
    "Esope reste ici et se repose",
    "Engage le jeu que je le gagne !",
    "La mère Gide digère mal",
    "Eh ! ça va, la vache ?",
    "Tu l'as trop écrasé, César, ce Port-Salut",
    "L'âme sœur, elle, rue, ose mal",
    )

# Test
print("Est-ce que les phrases ci-dessous sont des palindromes ?")
print((PATTERN := "{} - \"{}\" => {}").format(0, UNE_PHRASE := "C'est quoi ce truc…", est_palindrome(UNE_PHRASE)))
for numero, un_palindrome in enumerate(liste_palindromes):
    print(PATTERN.format(numero + 1, un_palindrome, est_palindrome(un_palindrome)))

print(('_' * 60) + "Fin du programme")