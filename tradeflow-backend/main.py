from fastapi import FastAPI
from services.option_chain import get_option_chain
from db.database import engine, Base
from models import user, portfolio, order  # Import models to register them
from routes import virtual_orders

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Include routers
app.include_router(virtual_orders.router)

@app.get("/")
def home():
    return {"message": "TradeFlow Backend Running 🚀"}

@app.get("/option-chain")
def option_chain():
    data = get_option_chain()
    return data
