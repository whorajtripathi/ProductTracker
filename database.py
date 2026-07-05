from sqlalchemy import create_engine;
from sqlalchemy.orm import sessionmaker;

db_url="postgresql://postgres:Rst2026%40@localhost:5432/RST"
engine=create_engine(db_url)
session=sessionmaker(autocommit=False,autoflush=False,bind=engine)

