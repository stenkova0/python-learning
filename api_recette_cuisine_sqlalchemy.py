from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine, String, Integer, Float
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column
from pydantic import BaseModel

creation_BDD = create_engine("sqlite:///une_base_de_donnée.db")
initialisation_BDD = sessionmaker(bind=creation_BDD)

class Base(DeclarativeBase):
    pass

class Recette(Base):
    __tablename__ = "recette"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    titre: Mapped[str] = mapped_column(String)
    difficulte: Mapped[str] = mapped_column(String)
    temps: Mapped[float] = mapped_column(Float)

Base.metadata.create_all(creation_BDD) #Création de la table

class RecetteModel(BaseModel): 
    titre: str
    difficulte: str
    temps: float

def get_session():
    session = initialisation_BDD()
    try:
        yield session
    finally:
        session.close()

app = FastAPI()

@app.get("/recette")
def afficher_recettes(session = Depends(get_session)):
    requete = session.query(Recette)
    recette = requete.all()
    return recette

@app.get("/recette/{id}")
# déclaration de la fonction. On a besoin que l'utilisateur saississent l'ID donc elle doit être présente en temps que variable
def afficher_recettes_ID(id: int, session = Depends(get_session)):
    # on fait une requête pour trouver le résultat. On commence par le filtre sur l'ID et on met le first pour qu'il s'arrête au premier résultat
    recette_trouvee = session.query(Recette).filter(Recette.id == id).first()
    # Si la requête pour trouver la recette donnée à l'ID correspondante n'existe pas, message d'erreur:
    if recette_trouvee == None:
        raise HTTPException(status_code=404, detail="Aucune recette à cette ID")
    # Si une donnée est trouvée il renvoie les informations
    print(type(recette_trouvee))
    print(recette_trouvee.titre)
    return recette_trouvee

# app.post("/recette")
@app.post("/recette", status_code=201)
# déclaration de la fonction. Les paramètres je n'arrive toujours pas à m'y faire. Il doit y avoir la classe Recette Pydantic car on va saisir des données
def ajout_recette(formulaire : RecetteModel, session = Depends(get_session)):
    # on créer une variable qui défini la correspondance des champs de la classe Pydantic avec celle de la Base Recette
    ajout = Recette(titre=formulaire.titre, difficulte=formulaire.difficulte, temps=formulaire.temps)
    # on ajoute au panier
    session.add(ajout)
    # on commit
    session.commit()
    # return qui renvoie un message confirmation
    return f"La recette {formulaire.titre} a été ajouté"

# app.delete("/recette")
@app.delete("/recette/{id}")
# déclaration de la fonction. On a besoin que l'utilisateur saisis une ID
def supprimer_recette(id : int, session = Depends(get_session)):
    # On cherche la recette via l'ID
    recette_trouvee = session.query(Recette).filter(Recette.id == id).first()
    # Si aucune recette n'est trouvée, message d'erreur
    if recette_trouvee == None:
        raise HTTPException(status_code=404, detail="Aucune recette à cette ID")
    # Si un résultat est trouvé on planifie sa suppression
    session.delete(recette_trouvee)
    # On exécute sa suppresion
    session.commit()
    # Message qui indique quelle recette a été supprimé
    return f"La recette {recette_trouvee.titre} a été supprimé"

@app.put("/recette/{id}")
def modifier_recette(id: int, formulaire: RecetteModel, session = Depends(get_session)):
    #on cherche la recette via l'ID
    recette_trouvee = session.query(Recette).filter(Recette.id == id).first()
    #si aucune recette n'est trouvée, message d'erreur
    if recette_trouvee == None:
        raise HTTPException(status_code=404, detail="Aucune recette à cette ID")
    recette_trouvee.titre = formulaire.titre
    recette_trouvee.difficulte = formulaire.difficulte
    recette_trouvee.temps = formulaire.temps
    session.commit()
    return f"La recette {recette_trouvee.titre} a été modifié"