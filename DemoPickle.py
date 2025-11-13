import pickle

class Poule:
    """Classe décrivant une poule"""
    def __init__(self, nom, nb_oeuf_par_jour=0):
        self._nom = nom
        self._nb_oeuf_par_jour = nb_oeuf_par_jour

    def __str__(self):
        return "Poule {} : {} oeuf(s) par jour".format(self._nom, self._nb_oeuf_par_jour)


# -------------------------
# Création des poules インスタンス作成
# -------------------------
paulette = Poule("Paulette", 2)
cocotte = Poule("Cocotte")

# -------------------------
# Sérialisation des poules オブジェクトのシリアライズ（ファイルに保存）
# -------------------------
with open('poules.p', 'wb') as f:
    pickle.dump(paulette, f)
    pickle.dump(cocotte, f)

# -------------------------
# Chargement des poules depuis le fichier オブジェクトのデシリアライズ（ファイルから読み込み）
# -------------------------
with open('poules.p', 'rb') as f:
    p1 = pickle.load(f)
    p2 = pickle.load(f)
    print(p1)
    print(p2)

    # Fichier terminé, lecture sécurisée 存在しないオブジェクトを読み込もうとするとエラー
    try:
        p3 = pickle.load(f)
    except EOFError:
        print("Erreur : plus d'objet à lire dans le fichier")
