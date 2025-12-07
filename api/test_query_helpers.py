# %%
from database import SessionLocal
from query_helpers import *

db = SessionLocal()

# %%
# movies = get_movies(db, limit=5)
# for movie in movies:
#     print(f"ID: {movie.movieId}, Title: {movie.title}, Genres: {movie.genres}")

# rating = get_rating(db, user_id=1, movie_id=1)
# print(f"UserID: {rating.userId}, MovieID: {rating.movieId}, Rating: {rating.rating}, Timestamp: {rating.timestamp}")

ratings= get_ratings(db, min_rating=4.5, limit=5)
print("\nFilms avec une note supérieure à 4.5:")
for movie in ratings:
    print(f"MovieID: {movie.movieId}, Rating: {movie.rating}, Timestamp: {rating.timestamp}")
db.close()
# %%
