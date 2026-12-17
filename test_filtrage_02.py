voitures = [
    {"modele": "Clio", "carburant": "essence", "km": 45000},
    {"modele": "Zoe", "carburant": "electrique", "km": 30000},
    {"modele": "308", "carburant": "diesel", "km": 120000},
    {"modele": "Model 3", "carburant": "electrique", "km": 80000},
    {"modele": "Golf", "carburant": "essence", "km": 95000}
]

def filtrer_voitures(liste, carburant = None, km_max = None):
    liste_voiture = liste
    liste_voiture_F1 = []
    liste_voiture_F2 = []
    if carburant == None and km_max == None:
        return liste_voiture

    if carburant != None:
        for chaque_voiture in liste_voiture:
            if chaque_voiture["carburant"] == carburant:
                liste_voiture_F1.append(chaque_voiture)
    else:
        liste_voiture_F1 = liste_voiture

    if km_max != None:
        for chaque_voiture in liste_voiture_F1:
            if chaque_voiture["km"] <= km_max:
                liste_voiture_F2.append(chaque_voiture)
    else:
        liste_voiture_F2 = liste_voiture_F1
    return liste_voiture_F2

print(filtrer_voitures(voitures))
print("-----")
print(filtrer_voitures(voitures, "electrique"))