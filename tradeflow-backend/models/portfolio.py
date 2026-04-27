from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from db.database import Base

class VirtualPortfolio(Base):
    __tablename__ = "virtual_portfolios"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)
    balance = Column(Float, default=100000.0)
    used_margin = Column(Float, default=0.0)
    total_pnl = Column(Float, default=0.0)

    user = relationship("User", back_populates="portfolio")
