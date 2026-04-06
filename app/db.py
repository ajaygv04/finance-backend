from sqlalchemy import create_engine as crt_engine
from sqlalchemy.orm import sessionmaker, declarative_base as dec_base

url = "sqlite:///./data.db"

engine = crt_engine(url, connect_args={"check_same_thread": False})

SessionL = sessionmaker(bind=engine, autoflush=False)

Base = dec_base()