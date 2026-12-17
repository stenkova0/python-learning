livres = [
    {"titre": "Dune", "auteur": "Herbert", "pages": 680},
    {"titre": "Fondation", "auteur": "Asimov", "pages": 220},
    {"titre": "Neuromancien", "auteur": "Gibson", "pages": 310},
    {"titre": "Le Cycle de Tschaï", "auteur": "Vance", "pages": 190},
    {"titre": "Hyperion", "auteur": "Simmons", "pages": 500}
]

def filtrer_livres(liste, auteur = None, pages_max = None):
    liste_livres = liste
    liste_livre_F1 = []
    liste_livre_F2 = []
    if auteur == None and pages_max == None:
        return liste_livres

    if auteur != None:
        for chaque_livres in liste_livres:
            if chaque_livres["auteur"] == auteur:
                liste_livre_F1.append(chaque_livres)
    else:
        liste_livre_F1 = liste_livres

    if pages_max != None:
        for chaque_livres in liste_livre_F1:
            if chaque_livres["pages"] <= pages_max:
                liste_livre_F2.append(chaque_livres)
    else:
        liste_livre_F2 = liste_livre_F1
    return liste_livre_F2

print(filtrer_livres(livres))
print(filtrer_livres(livres, "Asimov"))
print(filtrer_livres(livres, None, 400))
print(filtrer_livres(livres, "Gibson", 310))