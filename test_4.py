produits = [
    {"nom": "clavier", "prix": 45, "categorie": "informatique"},
    {"nom": "souris", "prix": 25, "categorie": "informatique"},
    {"nom": "casque", "prix": 80, "categorie": "audio"},
    {"nom": "enceinte", "prix": 120, "categorie": "audio"},
    {"nom": "webcam", "prix": 60, "categorie": "informatique"}
]

def filtrer_produits(liste, categorie = None, prix_max = None):
    liste_produits_init = liste
    liste_produit_filtre_cat = []
    liste_produit_filtre_prix = []
    if categorie == None and prix_max == None:
        return liste_produits_init
    
    if categorie != None:
        for chaque_produits in liste_produits_init:
            if chaque_produits["categorie"] == categorie:
                liste_produit_filtre_cat.append(chaque_produits)
    else:
        liste_produit_filtre_cat = liste_produits_init

    if prix_max != None:
        for chaque_produits in liste_produit_filtre_cat:
            if chaque_produits["prix"] <= prix_max:
                liste_produit_filtre_prix.append(chaque_produits)
    else:
        liste_produit_filtre_prix = liste_produit_filtre_cat
    return liste_produit_filtre_prix

print(filtrer_produits(produits))                    
print(filtrer_produits(produits, "informatique"))     
print(filtrer_produits(produits, prix_max=50))
print(filtrer_produits(produits, "audio", 100))