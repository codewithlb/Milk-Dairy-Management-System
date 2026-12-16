import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import payment
from app.routers import farmer
from app.routers import milk_collection
from app.routers import dashboard
from app.routers import report
from app.routers import ledger
from app.routers import auth


app = FastAPI(title="Milk Dairy Management API")


# CORS Configuration
cors_origins = os.getenv("CORS_ORIGINS", "").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register Routers
app.include_router(farmer.router)
app.include_router(milk_collection.router)
app.include_router(payment.router)
app.include_router(dashboard.router)
app.include_router(report.router)
app.include_router(ledger.router)
app.include_router(auth.router)


@app.get("/")
def home():
    return {
        "message": "Milk Dairy API Running 🚀"
    }