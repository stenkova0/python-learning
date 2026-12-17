class Employe:
    def __init__(self, nom, poste):
        self.nom = nom
        self.poste = poste

employes = [Employe("Martin", "dev"), Employe("Dupont", "design"), Employe("Leroy", "dev")]

# ZONE 1 : la fonction. Son seul travail : CHERCHER et renvoyer.
def trouver_employe(employes, nom):
    for chaque_employe in employes:
        if chaque_employe.nom == nom:
            return chaque_employe
    return None


# ZONE 2 : le code qui UTILISE la fonction. Collé à gauche, sans indentation.
employe_trouve = trouver_employe(employes, "Garcia")

if employe_trouve == None:
    print("Employé introuvable")
else:
    print(employe_trouve.poste)
