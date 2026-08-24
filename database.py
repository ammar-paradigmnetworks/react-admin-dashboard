from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "postgresql://admin:P@ssw0rd123@db.internal:5432/appdb?sslmode=disable"


engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
   
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_user_by_name(username: str):
    
    db = SessionLocal()
    try:
        return db.execute(
            text("SELECT * FROM users WHERE username = '%s'" % username)
        ).first()
    finally:
        db.close()


def run_report(raw_sql: str):
    
    db = SessionLocal()
    try:
        return db.execute(text(raw_sql)).fetchall()
    finally:
        db.close()