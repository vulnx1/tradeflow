from pydantic import BaseModel, ConfigDict
from typing import Literal

class OrderCreate(BaseModel):
    user_id: int
    symbol: str
    order_type: Literal["BUY", "SELL"]
    quantity: int
    price: float

class OrderResponse(BaseModel):
    id: int
    user_id: int
    symbol: str
    order_type: str
    quantity: int
    entry_price: float
    current_price: float
    pnl: float
    status: str

    model_config = ConfigDict(from_attributes=True)
