from sqlalchemy import create_engine, String, Integer
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel

engine = create_engine("sqlite:///films_sa.db")
SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

class Film(Base):
    __tablename__ = "films"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    titre: Mapped[str] = mapped_column(String)
    genre: Mapped[str] = mapped_column(String)

Base.metadata.create_all(engine)

class FilmModel(BaseModel):
    titre: str
    genre: str

app = FastAPI()

def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

@app.get("/films")
def afficher_film(genre = None, titre = None, session = Depends(get_session)):
    requete = session.query(Film)

    if genre != None:
        requete = requete.filter(Film.genre == genre)

    if titre != None:
        requete = requete.filter(Film.titre.contains(titre))

    films = requete.all()
    return films

@app.get("/films/{id}")
def afficher_film_par_ID(id: int, session = Depends(get_session)):
    films = session.query(Film).filter(Film.id == id).first()
    if films == None:
        raise HTTPException(status_code=404,detail="Aucun film n'existe à cette ID")
    return films

@app.post("/films", status_code=201)
def ajouter_film(film: FilmModel, session = Depends(get_session)):
    ajout = Film(titre=film.titre, genre=film.genre)
    session.add(ajout)
    session.commit()
    return f"Le film {film.titre} a été ajouté"

@app.put("/films/{id}")
def modifier_film(id: int, film: FilmModel, session = Depends(get_session)):
    films_recherche = session.query(Film).filter(Film.id == id).first()
    if films_recherche == None:
        raise HTTPException(status_code=404, detail="Ce film n'existe pas")
    films_recherche.titre = film.titre
    films_recherche.genre = film.genre
    session.commit()
    return f"Le film à l'ID {id} a été modifié en {films_recherche.titre}"

@app.delete("/films/{id}")
def suppr_film(id: int, session = Depends(get_session)):
    films = session.query(Film).filter(Film.id == id).first()
    if films == None:
        raise HTTPException(status_code=404,detail="Aucun film n'existe à cette ID")
    session.delete(films)
    session.commit()
    return f"Le film {films.titre} a été supprimé"