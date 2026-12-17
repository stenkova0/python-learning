from fastapi import FastAPI, HTTPException

produits = [
    {"nom": "clavier", "prix": 45},
    {"nom": "souris", "prix": 25},
    {"nom": "ecran", "prix": 300}
]

app = FastAPI()

@app.get("/produits/{nom}")
def afficher_produits(nom: str):
    for chaque_produits in produits:
        if chaque_produits["nom"].lower() == nom.lower():
            return chaque_produits
            
    raise HTTPException(status_code=404, detail="Aucune information sur ce produit")