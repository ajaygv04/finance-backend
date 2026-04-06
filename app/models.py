from sqlalchemy import Column,Integer,String,Float,ForeignKey
from app.db import Base

class User(Base):
    __tablename__="users"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
    role = Column(String)
    active = Column(Integer)


class Record(Base):
    __tablename__="records"

    id = Column(Integer,primary_key=True,index=True)
    amount = Column(Float)
    type = Column(String)
    category = Column(String)
    date = Column(String)
    note = Column(String)
    user_id = Column(Integer,ForeignKey("users.id"))