from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from db.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)

    portfolio = relationship("VirtualPortfolio", back_populates="user", uselist=False)
    orders = relationship("VirtualOrder", back_populates="user")
