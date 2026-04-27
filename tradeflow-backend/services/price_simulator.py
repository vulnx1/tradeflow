import random
from sqlalchemy.orm import Session
from models.order import VirtualOrder

def simulate_price_fluctuations(db: Session):
    """
    Simulates price updates for all OPEN virtual orders using random fluctuation.
    """
    open_orders = db.query(VirtualOrder).filter(VirtualOrder.status == "OPEN").all()
    
    for order in open_orders:
        # Simulate a random fluctuation between -0.5% and +0.5% of the current price
        fluctuation = random.uniform(-0.005, 0.005)
        new_price = order.current_price * (1 + fluctuation)
        
        # Ensure price doesn't drop below 0.05
        order.current_price = max(0.05, round(new_price, 2))
        
    db.commit()
    return len(open_orders)
