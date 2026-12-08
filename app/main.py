from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routes import auth, imoveis

Base.metadata.create_all(bind=engine)

app = FastAPI(title="CRM Imobiliario", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(imoveis.router)


@app.get("/")
def root():
    return {"status": "online", "app": "CRM Imobiliario"}
