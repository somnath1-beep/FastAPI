from fastapi import FastAPI
from .routers import post,user,auth,vote
from fastapi.middleware.cors import CORSMiddleware
from .database import engine

from . import models
#models.Base.metadata.create_all(bind=engine) #to create table in database
origins=["*"]# allow all origins to access the api
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)
@app.get('/')
def welcome():
    return {"message":"Hello World"}



