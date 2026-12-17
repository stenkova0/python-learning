from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json

def charger_taches(fichier):
    with open(fichier, "r") as fichier_taches:
        liste_tache = json.load(fichier_taches)
        return liste_tache

def sauvegarder_taches(fichier, liste_taches):
    with open(fichier, "w") as fichier_taches:
        json.dump(liste_taches, fichier_taches)

taches = charger_taches("liste_taches.json")

class TacheModel(BaseModel):
    titre: str
    priorite: str

app = FastAPI()

@app.get("/taches")
def filtrer(priorite: str = None, titre: str = None):
    ensemble_taches = taches
    ensemble_taches_actualiser = []
    ensemble_taches_final = []

    if priorite == None and titre == None:
        return ensemble_taches
    else:
        if priorite != None:
            for chaque_taches in ensemble_taches:
                if chaque_taches["priorite"].lower() == priorite:
                    ensemble_taches_actualiser.append(chaque_taches)
        else:
            ensemble_taches_actualiser = ensemble_taches

        if titre != None:
            for chaque_taches in ensemble_taches_actualiser:
                if titre.lower() in chaque_taches["titre"].lower():
                    ensemble_taches_final.append(chaque_taches)
        else:
            ensemble_taches_final = ensemble_taches_actualiser

    return ensemble_taches_final

#@app.get("/taches/urgente")
#def chercher_taches_urgente():
#    liste_taches_urgente = []
#    for chaques_taches in taches:
#        if chaques_taches["priorite"].lower() == "haute":
#            liste_taches_urgente.append(chaques_taches)
#    return liste_taches_urgente

@app.get("/taches/{titre}")
def chercher_taches(titre: str):
    for chaque_taches in taches:
        if chaque_taches["titre"] == titre:
            return chaque_taches
    raise HTTPException(status_code=404, detail="Cette tâche n'existe pas")

@app.post("/taches", status_code=201)
def ajouter_taches(taches_n: TacheModel):
    taches.append({"titre": taches_n.titre, "priorite": taches_n.priorite})
    sauvegarder_taches("liste_taches.json", taches)
    return {"message": f"Tache {taches_n.titre} ajouté"}

@app.delete("/taches/{titre}")
def supprimer_taches(titre: str):
    for chaque_taches in taches:
        if chaque_taches["titre"] == titre:
            taches.remove(chaque_taches)
            sauvegarder_taches("listes_taches.json", taches)
            return f"La tâche {chaque_taches['titre']} a été supprimé"
    raise HTTPException(status_code=404, detail="Cette tâche n'existe pas")

@app.put("/taches/{titre}")
def modifier_taches_priorite(titre: str, taches_update: TacheModel):
    for chaque_taches in taches:
        if chaque_taches["titre"] == titre:
            chaque_taches["priorite"] = taches_update.priorite
            sauvegarder_taches("listes_taches.json", taches)
            return chaque_taches
    raise HTTPException(status_code=404, detail="Cette tâche n'existe pas")