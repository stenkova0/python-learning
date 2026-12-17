from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

connexion = sqlite3.connect("films.db", check_same_thread=False)
curseur = connexion.cursor()

curseur.execute("""
    CREATE TABLE IF NOT EXISTS films(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titre TEXT,
        genre TEXT
    )
""")

class Film:
    def __init__(self, id, titre, genre):
        self.id = id
        self.titre = titre
        self.genre = genre

film = Film(1, "Alien", "SF")
print(film.titre)
curseur.execute("SELECT * FROM films WHERE id = ?", (1,))
ligne = curseur.fetchone()
print(ligne)
print(ligne.titre)