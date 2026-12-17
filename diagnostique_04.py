class Produit:
    def __init__(self, nom: str, prix: float, categorie: str):
        self.nom = nom
        self.prix = prix
        self.categorie = categorie

produits = [Produit("clavier", 45, "informatique"), Produit("casque", 80, "audio"), Produit("souris", 25, "informatique"), Produit("enceinte", 120, "audio")]

def produits_par_categorie(produits, categorie):
    stockage_produit = []
    for chaque_produit in produits:
        if chaque_produit.categorie == categorie:
            stockage_produit.append(chaque_produit)
    return stockage_produit

produits_audio = produits_par_categorie(produits, "audio")

if produits_audio == []:
    print("Catégorie introuvable")
else:
    for chaque_produit in produits_audio:
        print(chaque_produit.nom)