notes = [12, 7, 15, 4, 18, 9, 14, 3]

def notes_au_dessus(liste, seuil):
    notes_au_dessus_liste = []
    for chaque_notes in liste:
        if chaque_notes > seuil:
            notes_au_dessus_liste.append(chaque_notes)
    return notes_au_dessus_liste

print(notes_au_dessus(notes, 10))
print(notes_au_dessus(notes, 15))

print("-----")

produits = [
    {"nom": "clavier", "prix": 45},
    {"nom": "souris", "prix": 25},
    {"nom": "écran", "prix": 300},
    {"nom": "casque", "prix": 80},
    {"nom": "webcam", "prix": 60}
]

def produits_chers(liste, budget):
    liste_produit_achetable = []
    for chaque_produits in liste:
        if chaque_produits["prix"] > budget:
            liste_produit_achetable.append(chaque_produits)
    return liste_produit_achetable

print(produits_chers(produits, 50))
print(produits_chers(produits, 250))

print("-----")

produits_a = [
    {"nom": "café", "stock": 12},
    {"nom": "thé", "stock": 0},
    {"nom": "jus", "stock": 5},
    {"nom": "eau", "stock": 0}
]

def en_rupture(liste):
    liste_produit_en_rupture = []
    for chaque_produits in liste:
        if chaque_produits["stock"] <= 0:
            liste_produit_en_rupture.append(chaque_produits)
    return liste_produit_en_rupture

print(en_rupture(produits_a))

print("-----")

eleves = [
    {"prenom": "Alice", "niveau": "Avancé"},
    {"prenom": "Bob", "niveau": "avancé"},
    {"prenom": "Clara", "niveau": "AVANCÉ"},
    {"prenom": "David", "niveau": "débutant"}
]

def trouver_avances_liste(liste):
    liste_eleves_avances = []
    for chaque_eleves in liste:
        if chaque_eleves["niveau"].lower() == "avancé":
            liste_eleves_avances.append(chaque_eleves)
    return liste_eleves_avances

print(trouver_avances_liste(eleves))

print("-----")

#@app.get("/produits/")
#def renvoi_produits():
    #return produits

print("-----")

employes = [
    {"nom": "Martin", "departement": "ventes", "salaire": 2800},
    {"nom": "Dupont", "departement": "tech", "salaire": 3500},
    {"nom": "Leroy", "departement": "ventes", "salaire": 3100},
    {"nom": "Petit", "departement": "tech", "salaire": 2900}
]

def employes_par_departement(liste, dept):
    liste_employe_aff = []
    for chaque_employe in liste:
        if chaque_employe["departement"] == dept:
            liste_employe_aff.append(chaque_employe)
    return liste_employe_aff

print(employes_par_departement(employes, "ventes"))

def trouver_employe(liste, recherche):
    liste_employe_aff = []
    for chaque_employe in liste:
        if recherche.lower() in chaque_employe["nom"].lower():
            liste_employe_aff.append(chaque_employe)
    return liste_employe_aff

print(trouver_employe(employes, "pet"))

def filtrer_employes(liste, dept = None, salaire_min = None):
    liste_employe = liste
    liste_employe_departement = []
    liste_employe_salaire = []

    if dept == None and salaire_min == None:
        return liste_employe

    if dept != None:
        for chaque_employe in liste_employe:
            if chaque_employe["departement"] == dept:
                liste_employe_departement.append(chaque_employe)
    else:
        liste_employe_departement = liste_employe

    if salaire_min != None:
        for chaque_employe in liste_employe_departement:
            if chaque_employe["salaire"] >= salaire_min:
                liste_employe_salaire.append(chaque_employe)
    else:
        liste_employe_salaire = liste_employe_departement
    return liste_employe_salaire

print(filtrer_employes(employes, "ventes", 3000))