from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

class CommandeModel(BaseModel):
    client: str
    montant: float
    statut: str

commandes = [
    {"client": "Alice", "montant": 150, "statut": "livrée"},
    {"client": "Bob", "montant": 80, "statut": "en cours"},
    {"client": "Alice", "montant": 200, "statut": "en cours"},
    {"client": "Clara", "montant": 45, "statut": "livrée"},
    {"client": "Bob", "montant": 300, "statut": "livrée"}
]

def commandes_en_cours(liste):
    liste_avec_filtre = []
    for chaque_commandes in liste:
        if chaque_commandes["statut"].lower() == "en cours".lower():
            liste_avec_filtre.append(chaque_commandes)
    return liste_avec_filtre

@app.post("/commandes", status_code = 201)
def ajout_commande(commande: CommandeModel):
    commandes.append({"client": commande.client, "montant": commande.montant, "statut": commande.statut})
    return f"La commande de {commande.client} a été ajouté"