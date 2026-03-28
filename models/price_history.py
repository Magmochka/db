from sqlalchemy import Column, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .base import BaseModel
from datetime import datetime

class PriceHistory(BaseModel):
    product_id = Column(ForeignKey('product.id'))
    old_price = Column(Float, nullable=False)
    new_price = Column(Float, nullable=False)
    changed_at = Column(DateTime, default=datetime.utcnow)

    product = relationship("Product", backref="price_history")