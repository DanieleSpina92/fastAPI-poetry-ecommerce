from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.base import Base

DATABASE_URL = "sqlite:///./database.db"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}  # SQLite
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


from app.models import product, order_item, cart_item, order

Base.metadata.create_all(bind=engine)


def test_db_connection():
    try:
        with SessionLocal() as session:
            count = session.query(product.Product).count()
            print(f"Connected! Nuumber products: {count}")
    except Exception as e:
        print("Error connection!:", e)


if __name__ == "__main__":
    test_db_connection()