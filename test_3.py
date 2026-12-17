from fastapi import FastAPI

app = FastAPI()

films = [
    {"titre": "Alien", "realisateur": "Ridley Scott", "genre": "SF"},
    {"titre": "Inception", "realisateur": "Christopher Nolan", "genre": "sf"},
    {"titre": "Dune", "realisateur": "Denis Villeneuve", "genre": "Sf"},
    {"titre": "Titanic", "realisateur": "James Cameron", "genre": "Drame"}
]

def films_par_genre(liste, genre):
    liste_film_par_genre = []
    for chaque_film in liste:
        if chaque_film["genre"].lower() == genre.lower():
            liste_film_par_genre.append(chaque_film)
    return liste_film_par_genre

print(films_par_genre(films, "sf"))

@app.get("/films/")
def rechercher_film(genre: str = None, realisateur: str = None):
    liste_film = films
    liste_film_avec_filtre_genre = []
    liste_film_avec_filtre_realisateur = []
    if genre == None and realisateur == None:
        return liste_film

    if genre != None:
        for chaque_film in liste_film:
            if chaque_film["genre"].lower() == genre.lower():
                liste_film_avec_filtre_genre.append(chaque_film)
    else:
        liste_film_avec_filtre_genre = liste_film

    if realisateur != None:
        for chaque_film in liste_film_avec_filtre_genre:
            if chaque_film["realisateur"].lower() == realisateur.lower():
                liste_film_avec_filtre_realisateur.append(chaque_film)
    else:
        liste_film_avec_filtre_realisateur = liste_film_avec_filtre_genre

    return liste_film_avec_filtre_realisateur