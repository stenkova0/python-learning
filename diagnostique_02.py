class Livre():
    def __init__(self, titre, auteur, pages):
        self.titre = titre
        self.auteur = auteur
        self.pages = pages

    def est_long(self):
        if self.pages > 300:
            return True
        else:
            return False

liste_livres = [Livre("Dune","Herbert", 680), Livre("Fondation", "Asimov", 220), Livre("Hyperion", "Simmons", 500)]

for chaque_livre in liste_livres:
    if chaque_livre.est_long():
        print(f"{chaque_livre.titre} | {chaque_livre.pages}")

print("-----")

def chercher_livre(livres, titre):
    for chaque_livre in livres:
        print("Je regarde :", chaque_livre.titre)
        if chaque_livre.titre == titre:
            return chaque_livre
    return None
            
livre_trouve = chercher_livre(liste_livres, "Hyperion")

if livre_trouve == None:
    print("Livre introuvable")
else:
    print(livre_trouve.auteur)

print(livre_trouve)

ligne = ("Neuromancien", "Gibson", 310)
livre_depuis_la_base = Livre(ligne[0], ligne[1], ligne[2])
print(livre_depuis_la_base.auteur)
