from sqlalchemy import Column, Integer, String, Float, Boolean, Text, DateTime
from sqlalchemy.sql import func
from pydantic import BaseModel
from sqlalchemy.ext.declarative import declarative_base
from typing import Optional

Base = declarative_base()

class Product(Base):
    __tablename__ = 'products'

    product_id = Column(Integer, primary_key=True, autoincrement=True)
    product_name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    price = Column(Float(precision=2), nullable=False)  # DECIMAL(10,2) in SQL
    stock_quantity = Column(Integer, nullable=False)
    rating = Column(Float(precision=2))  # DECIMAL(3,2) in SQL
    is_available = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    description = Column(Text)

    def __repr__(self):
        return f"<Product(name='{self.product_name}', category='{self.category}', price={self.price})>"
    
    
# Pydantic model for response/request validation
class ProductBase(BaseModel):
    product_name: str
    category: str
    price: float
    stock_quantity: int
    rating: Optional[float] = None
    is_available: bool = True
    description: Optional[str] = None

