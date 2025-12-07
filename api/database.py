"""Database configuration"""
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./movies.db"

# Create a database engine that establishes the connection to our SQLite database (movies.db).
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False} # allow SQLite usage with multiple connections
)

# Define SessionLocal, which allows creating sessions to interact with the database.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Define Base, which serves as the base class for our SQLAlchemy models.
Base = declarative_base()

if __name__ == "__main__":
    try:
        with engine.connect() as conn:
            print("Database connection successful")
    except Exception as e:
        print(f"Database connection error: {e}")
