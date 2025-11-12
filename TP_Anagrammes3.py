# TP : Palindromes
print("Anagramme v3".center(80, '_'))


def normaliser_chaine_de_caracteres(chaine_de_caracteres):
    """
    Normalise une chaîne de caractères en supprimant les accents, les ligatures, les espaces et les caractères spéciaux
    :param chaine_de_caracteres: La chaîne de caractères à normaliser
    :return: La chaîne de caractères normalisée
    """
    chaine_normalisee = str(chaine_de_caracteres).strip().lower()
    transformation = str.maketrans(
        "àäâéèëêïîöôùüûÿŷç",  # Caractère à modifier
        "aaaeeeeiioouuuyyc",  # Caractères à remplacer
        "(&#~-_.…?,;:!) '’\"\t\n"  # Caractères à supprimer (à compléter en fonction)
    )
    chaine_normalisee = chaine_normalisee.translate(transformation)
    ligatures = str.maketrans({'æ': "ae", 'œ': "oe"})
    chaine_normalisee = chaine_normalisee.translate(ligatures)
    return chaine_normalisee


def decomposition_phrase(phrase):
    """
    Décompose une phrase en un dictionnaire de caractères
    :param phrase: La phrase à décomposer
    :return: Un dictionnaire de caractères avec les caractères de la phrase en clef et leur nombre d'occurrences
    """
    phrase = normaliser_chaine_de_caracteres(phrase)
    dictionnaire = {}
    for caractere in phrase:
        dictionnaire[caractere] = phrase.count(caractere)
    dictionnaire = dict(sorted(dictionnaire.items()))
    # print(une_phrase, un_dictionnaire)
    return dictionnaire


def est_une_anagramme(phrase_originale, phrase_a_tester):
    """
    Détermine si une expression est une anagramme d'une phrase
    :param phrase_originale: La phrase originale
    :param phrase_a_tester: La phrase à tester
    :return: True si la phrase est une anagramme, False sinon
    """
    decomposition_originale = decomposition_phrase(phrase_originale)
    decomposition_a_tester = decomposition_phrase(phrase_a_tester)
    if len(decomposition_originale) != len(decomposition_a_tester):
        return False
    if decomposition_originale.keys() != decomposition_a_tester.keys():
        return False
    if decomposition_originale.items() != decomposition_a_tester.items():
        return False
    # for caractere, nombre in dict_1.items():
    #     if dict_2[caractere] != nombre: return False
    return True


dictionnaire_anagrammes = {
    "Chien": "Niche",
    "Pablo Picasso": "Pascal Obispo",
    "Alcofribas Nasier": "François Rabelais",
    "Albert Einstein": "Rien n’est établi",
    "Léonard de Vinci": "Créa le don divin",
    "Alain Chabat": "Habita Canal",
    }

# On teste une première phrase
print("Est-ce qu'il s'agit d'une anagramme ?")
PATTERN = "\t• \"{}\" : \"{}\" ? {}"
PHRASE_ORIGINALE = "C'est quoi ce truc…"
PHRASE_A_TESTER = "C'est quoi ce machin…"
print(PATTERN.format(
    PHRASE_ORIGINALE,
    PHRASE_A_TESTER,
    est_une_anagramme(PHRASE_ORIGINALE, PHRASE_A_TESTER)))
for phrase_originale, phrase_a_tester in dictionnaire_anagrammes.items():
    print(PATTERN.format(
        phrase_originale,
        phrase_a_tester,
        est_une_anagramme(phrase_originale, phrase_a_tester))
    )

print(('_' * 60) + "Fin du programme")