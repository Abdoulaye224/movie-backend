# %%
from database import SessionLocal
from models import Movie, Rating, Tag, Link

db = SessionLocal()

# %%
# Test retrieving a few movies
movies = db.query(Movie).limit(5).all()

for movie in movies:
    print(f"ID: {movie.movieId}, Title: {movie.title}, Genres: {movie.genres}")

# %%
# Retrieve action movies
actions_movies = db.query(Movie).filter(Movie.genres.like('%Action%')).limit(5).all()
print("\nAction Movies:")
for movie in actions_movies:
    print(f"ID: {movie.movieId}, Title: {movie.title}, Genres: {movie.genres}")


# %%
# Test retrieving ratings
ratings = db.query(Rating).limit(5).all()
print("## Ratings of a few movies:")
for rating in ratings:
    print(f"UserID: {rating.userId}, MovieID: {rating.movieId}, Rating: {rating.rating}, Timestamp: {rating.timestamp}")

# %%
# Retrieve movies with ratings higher than 4.5
high_rated_movies = (db.query(Movie, Rating)
                    .join(Rating)
                     .filter(Rating.rating > 4.5)
                     .limit(5)
                     .all())
print("\nMovies with a rating higher than 4.5:")
for movie, rating in high_rated_movies:
    print(f"ID: {movie.movieId}, Title: {movie.title}, Genres: {movie.genres}, Rating: {rating.rating}")

# %%
# Retrieve tags associated with movies
tags = db.query(Tag).limit(10).all()
print("\nTags of a few movies:")
for tag in tags:
    print(f"UserID: {tag.userId}, MovieID: {tag.movieId}, Tag: {tag.tag}, Timestamp: {tag.timestamp}")

# %%
# Test the Link class
links = db.query(Link).limit(5).all()
print("\nLinks of a few movies:")
for link in links:
    print(f"MovieID: {link.movieId}, IMDbID: {link.imdbId}, TMDbID: {link.tmdbId}")
# %%
# Close the database session
db.close()
# %%
