from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

liste_livre = [
    {"titre": "Fondation", "auteur": "Isaac Asimov", "genre": "Science-fiction"},
    {"titre": "Tout s'effondre", "auteur": "Chinua Achebe", "genre": "Romanesque"},
    {"titre": "Contes", "auteur": "Hans Christian Andersen", "genre": "Romanesque"}
]

class LivreModel(BaseModel):
    titre: str
    auteur: str
    genre: str

@app.get("/livres")
def aff_liste_livre(genre: str = None):
    aff_liste_livre_avc_genre = []
    if genre != None:
        for chaque_livre in liste_livre:
            if chaque_livre["genre"] == genre:
                aff_liste_livre_avc_genre.append(chaque_livre)
    else:
        aff_liste_livre_avc_genre = liste_livre
    return aff_liste_livre_avc_genre

@app.get("/livres/{titre}")
def chercher_livre(titre: str):
    for chaque_livre in liste_livre:
        if chaque_livre["titre"] == titre:
            return chaque_livre
        
    raise HTTPException(status_code=404, detail=("Ce livre n'existe pas"))

@app.post("/livres", status_code=201)
def ajouter_livre(livre: LivreModel):
    liste_livre.append({"titre": livre.titre, "auteur": livre.auteur, "genre": livre.genre})
    return liste_livre