# TP : Palindromes
print("Palindromes v1".center(80, '_'))


def est_palindrome(phrase):
    """
    Détermine si une phrase est un palindrome
    :param phrase: La phrase à tester
    :return: True si la phrase est un palindrome, False sinon
    """
    phrase = phrase.lower().replace(' ', '')
    longueur = len(phrase)
    for index_caractere in range(longueur):
        if phrase[index_caractere] != phrase[longueur - index_caractere - 1]: return False
    return True


# Liste des palindromes stockés dans un tuple
liste_palindromes = (
    "Laval",
    "Radar",
    "Esope reste ici et se repose",
    "Engage le jeu que je le gagne !",
    "La mère Gide digère mal",
    "Eh ! ça va, la vache ?",
    "Tu l'as trop écrasé, César, ce Port-Salut",
    "L'âme sœur, elle, rue, ose mal",
)

# On teste une première phrase
print("Est-ce que les phrases ci-dessous sont des palindromes ?")
PATTERN = "{} - \"{}\" => {}"
PHRASE = "C'est quoi ce truc…"
print(PATTERN.format(0, "C'est quoi ce truc…", est_palindrome(PHRASE)))

# On teste les phrases de la liste
for index, palindrome in enumerate(liste_palindromes):
    print(PATTERN.format(index + 1, palindrome, est_palindrome(palindrome)))

print(('_' * 60) + "Fin du programme")