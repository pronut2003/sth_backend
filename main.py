from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.mysqldb import Base, engine
import os
from controller.init import *

ENV = os.getenv("ENV")

app = FastAPI(
    docs_url="/docs" if ENV == "dev" else None,
    redoc_url="/redoc" if ENV == "dev" else None,
    openapi_url="/openapi.json" if ENV == "dev" else None
)

#Enable Cors
origins = [
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

#Create Tables
Base.metadata.create_all(bind = engine)

#Register all routes
app.include_router(userrouter)

@app.get("/")
def home():
    return "Started...."