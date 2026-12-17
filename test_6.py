employes = [
    {"nom": "Martin", "poste": "dev", "experience": 3},
    {"nom": "Dupont", "poste": "design", "experience": 7},
    {"nom": "Leroy", "poste": "dev", "experience": 10},
    {"nom": "Petit", "poste": "design", "experience": 2},
    {"nom": "Garcia", "poste": "dev", "experience": 5}
]

def filtrer_employes(liste, poste=None, exp_min=None):
    liste_employe = liste
    liste_employe_F1 = []
    liste_employe_F2 = []
    if poste == None and exp_min == None:
        return liste_employe

    if poste != None:
        for chaque_employe in liste_employe:
            if chaque_employe["poste"].lower() == poste.lower():
                liste_employe_F1.append(chaque_employe)
    else:
        liste_employe_F1 = liste_employe

    if exp_min != None:
        for chaque_employe in liste_employe_F1:
            if chaque_employe["experience"] >= exp_min:
                liste_employe_F2.append(chaque_employe)
    else:
        liste_employe_F2 = liste_employe_F1
    return liste_employe_F2

print(filtrer_employes(employes))
print(filtrer_employes(employes, "dev"))
print(filtrer_employes(employes, None, 7))
print(filtrer_employes(employes, "design", 5))