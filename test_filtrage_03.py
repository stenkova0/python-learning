appartements = [
    {"ville": "Lyon", "pieces": 3, "loyer": 950},
    {"ville": "Paris", "pieces": 2, "loyer": 1400},
    {"ville": "Lyon", "pieces": 1, "loyer": 600},
    {"ville": "Nantes", "pieces": 4, "loyer": 1100},
    {"ville": "Lyon", "pieces": 2, "loyer": 780}
]

def filtrer_apparts(liste, ville = None, loyer_max = None):
    liste_appart = liste
    liste_appart_F1 = []
    liste_appart_F2 = []
    if ville == None and loyer_max == None:
        return liste_appart

    if ville != None:
        for chaque_ville in liste_appart:
            if chaque_ville["ville"] == ville:
                liste_appart_F1.append(chaque_ville)
    else:
        liste_appart_F1 = liste_appart

    if loyer_max != None:
        for chaque_ville in liste_appart_F1:
            if chaque_ville["loyer"] <= loyer_max:
                liste_appart_F2.append(chaque_ville)
    else:
        liste_appart_F2 = liste_appart_F1
    return liste_appart_F2

print(filtrer_apparts(appartements))
print(filtrer_apparts(appartements, "Paris"))
print(filtrer_apparts(appartements, None, 800))
print(filtrer_apparts(appartements, "Lyon", 600))