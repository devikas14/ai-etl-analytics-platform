from fastapi import FastAPI
from app.database import engine, Base
from app.routes.ingestion import router as ingestion_router

from app.models import ingestion

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(ingestion_router, prefix="/api")


@app.get("/")
def home():
    
    return {"message": "AI ETL Pipeline Running"}