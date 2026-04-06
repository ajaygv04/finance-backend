from fastapi import FastAPI
from app.db import engine
from app import models
from app.routers import users,records,summary

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users.r)
app.include_router(records.r)
app.include_router(summary.r)