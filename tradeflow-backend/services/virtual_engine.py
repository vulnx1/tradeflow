from sqlalchemy.orm import Session
from models.order import VirtualOrder
from models.portfolio import VirtualPortfolio

def calculate_pnl(order: VirtualOrder) -> float:
    """Calculates P&L for a single order."""
    if order.order_type == "BUY":
        return (order.current_price - order.entry_price) * order.quantity
    elif order.order_type == "SELL":
        return (order.entry_price - order.current_price) * order.quantity
    return 0.0

def update_all_open_orders_pnl(db: Session):
    """
    Updates the PnL for all OPEN orders based on their current price.
    Returns the total number of updated orders.
    """
    open_orders = db.query(VirtualOrder).filter(VirtualOrder.status == "OPEN").all()
    
    for order in open_orders:
        order.pnl = round(calculate_pnl(order), 2)
        
    db.commit()
    return len(open_orders)

def process_order_exit(db: Session, order: VirtualOrder, portfolio: VirtualPortfolio):
    """
    Handles the logic for exiting an order: calculating final PnL,
    updating status, and updating the user's portfolio balance.
    """
    final_pnl = round(calculate_pnl(order), 2)
    
    order.pnl = final_pnl
    order.status = "CLOSED"
    
    # Update portfolio
    portfolio.total_pnl += final_pnl
    portfolio.balance += final_pnl
    
    db.commit()
    db.refresh(order)
    db.refresh(portfolio)
    
    return order
