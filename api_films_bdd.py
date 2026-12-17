from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()
connexion = sqlite3.connect("films.db", check_same_thread=False)
curseur = connexion.cursor()

curseur.execute("""
    CREATE TABLE IF NOT EXISTS films(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titre TEXT,
        genre TEXT
    )
""")

class FilmModel(BaseModel):
    titre: str
    genre: str

@app.get("/films")
def afficher_films():
    curseur.execute("SELECT * FROM films")
    resultats_recherche = curseur.fetchall()
    return resultats_recherche

@app.get("/films/{id}")
def afficher_films_par_id(id: int):
    curseur.execute("SELECT * FROM films WHERE id = ?", (id,))
    resultats_recherche = curseur.fetchone()
    if resultats_recherche == None:
        raise HTTPException(status_code=404, detail="Ce film n'existe pas")
    else:
        return resultats_recherche

@app.post("/films", status_code=201)
def ajouter_film(film: FilmModel):
    curseur.execute("INSERT INTO films (titre, genre) VALUES (?, ?)", (film.titre, film.genre))
    connexion.commit()
    return {"message": f"Film {film.titre} ajouté"}

@app.put("/films/{id}")
def modifier_film(id: int, film: FilmModel):
    curseur.execute("UPDATE films SET titre = ?, genre = ? WHERE id = ?", (film.titre, film.genre, id))
    connexion.commit()
    if curseur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Ce film n'existe pas")

    return {"message": f"Le film a l'ID {id} a été modifié"}

@app.delete("/films/{id}")
def supprimer_film(id: int):
    curseur.execute("DELETE FROM films WHERE id = ?", (id,))
    connexion.commit()
    if curseur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Ce film n'existe pas")

    return {"message": f"Le film a l'ID {id} a été supprimé"}

