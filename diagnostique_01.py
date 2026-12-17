#Listes et tuples

films = ["Alien", "Dune", "Heat"]
ligne = (1, "Interstellar", "Science-fiction")

print(films[1])
print(ligne[1])
print(ligne[2])

print("-----")

#Dictionnaires
film = {"titre": "Alien", "annee": 1979, "genre": "SF"}

print(film["annee"])
film["genre"] = "Horreur"
print(film["genre"])
film.update({"realisateur": "Ridley Scott"})
film["note"] = "8/10"
print(film)

#Fonctions
def decrire_film(film):
    return f"{film['titre']} ({film['annee']}) - {film['genre']}"

print(decrire_film(film))
print("-----")

# Classes et objets
class Film():
    def __init__(self, titre, annee, genre, description):
        self.titre = titre
        self.annee = annee
        self.genre = genre
        self.description = description

    def decrire(self):
        return f"{self.titre} ({self.annee}) - {self.genre}"

#film_alien = Film("Alien", 1979, "Horreur")
#film_dune = Film("Dune", 2021, "Science-fiction")

#print(film_alien.titre)
#print(film_dune.titre)
#print(film["titre"])

#print(film_alien.decrire())
#print(film_dune.decrire())

films = [Film("Alien", 1979, "Horreur", "Alien, le huitième passager (1979) est un film américano-britannique de science-fiction et d'horreur réalisé par Ridley Scott, sur un scénario de Dan O'Bannon (avec Walter Hill). C'est le premier volet de la saga Alien."), Film("Dune", 2021, "Science-fiction", "Dune (Dune : Première Partie) est un film de science-fiction épique de 2021 réalisé par Denis Villeneuve et adapté de la première moitié du roman de Frank Herbert."), Film("Heat", 1995, "Policier", "Heat est un film policier et thriller américain écrit et réalisé par Michael Mann, avec Robert De Niro et Al Pacino. Il met en scène l'affrontement à Los Angeles entre Neil McCauley, un braqueur professionnel méthodique et solitaire, et Vincent Hanna, un lieutenant de police de la LAPD obsédé par son métier")]

for chaque_film in films:
    if chaque_film.annee > 2000:
        print(chaque_film.description)