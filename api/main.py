from fastapi import FastAPI, HTTPException, Query, Path, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from database import SessionLocal
import query_helpers as helpers
import schemas

api_description = """ Bienvenue dans l'API MovieLens!"""
app = FastAPI(
    title="MovieLens API",
    description=api_description,
    version="0.1", 
)

def get_db():
    """Dependency that provides a database session."""
    db = SessionLocal()
    try:
        yield db # Provide the database session to the caller and ensure it's closed afterward
    finally:
        db.close()

# Endpoint to test the API health
@app.get(
    "/", 
    summary="API Health Check",
    description="Vérifie si l'API fonctionne correctement.",
    response_description="Message de statut de l'API",
    operation_id="health_check",
    tags=["Monitoring"]
)

async def root():
    return {"message": "API is up and running!"}


# Endpoint pour obtenir un film par son ID
@app.get(
    "/movies/{movie_id}",
    summary="Obtenir un film par son ID",
    description="Retourne les informations d’un film en utilisant son `movieId`.",
    response_description="Détails du film",
    response_model=schemas.MovieDetailed,
    tags=["films"],
)
def read_movie(movie_id: int = Path(..., description="L'identifiant unique du film"), db: Session = Depends(get_db)):
    movie = helpers.get_movie(db, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail=f"Film avec l'ID {movie_id} non trouvé")
    return movie


#### Endpoint pour obtenir une liste des films (avec pagination et filtres facultatifs title, genre, skip, limit)
@app.get(
    "/movies",
    summary="Lister les films",
    description="Retourne une liste de films avec pagination et filtres optionnels par titre ou genre.",
    response_description="Liste de films",
    response_model=List[schemas.MovieSimple],
    tags=["films"],
)
def list_movies(
    skip: int = Query(0, ge=0, description="Nombre de résultats à ignorer"),
    limit: int = Query(100, le=1000, description="Nombre maximal de résultats à retourner"),
    title: str = Query(None, description="Filtre par titre"),
    genre: str = Query(None, description="Filtre par genre"),
    db: Session = Depends(get_db)
):
    movies = helpers.get_movies(db, skip=skip, limit=limit, title=title, genre=genre)
    return movies