from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from db.database import get_db
from models.user import User
from models.portfolio import VirtualPortfolio
from models.order import VirtualOrder
from schemas.order_schema import OrderCreate, OrderResponse
from services.virtual_engine import update_all_open_orders_pnl, process_order_exit
from services.price_simulator import simulate_price_fluctuations

router = APIRouter(prefix="/virtual", tags=["Virtual Trading"])

@router.post("/order", response_model=OrderResponse)
def create_virtual_order(order_in: OrderCreate, db: Session = Depends(get_db)):
    # Verify user exists
    user = db.query(User).filter(User.id == order_in.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    # Create order
    new_order = VirtualOrder(
        user_id=order_in.user_id,
        symbol=order_in.symbol,
        order_type=order_in.order_type,
        quantity=order_in.quantity,
        entry_price=order_in.price,
        current_price=order_in.price,
        status="OPEN"
    )
    
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    
    return new_order

@router.get("/orders/{user_id}", response_model=List[OrderResponse])
def get_user_orders(user_id: int, db: Session = Depends(get_db)):
    orders = db.query(VirtualOrder).filter(VirtualOrder.user_id == user_id).all()
    return orders

@router.post("/order/{order_id}/exit", response_model=OrderResponse)
def exit_virtual_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(VirtualOrder).filter(VirtualOrder.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if order.status == "CLOSED":
        raise HTTPException(status_code=400, detail="Order is already closed")
        
    portfolio = db.query(VirtualPortfolio).filter(VirtualPortfolio.user_id == order.user_id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="User portfolio not found")
        
    # Process exit and update PnL
    updated_order = process_order_exit(db, order, portfolio)
    
    return updated_order

@router.post("/admin/simulate")
def simulate_market_prices(db: Session = Depends(get_db)):
    """
    Manually triggers a price simulation and PnL update for all open orders.
    """
    # 1. Update prices with random fluctuations
    updated_count = simulate_price_fluctuations(db)
    
    # 2. Update PnL based on the new prices
    update_all_open_orders_pnl(db)
    
    return {"message": f"Simulated prices and updated PnL for {updated_count} open orders."}
