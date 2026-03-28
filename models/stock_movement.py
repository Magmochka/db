class StockMovement(BaseModel):
    type = Column(Enum(StockMovementType))
    quantity = Column(Integer, nullable=False)
    warehouse_from_id = Column(ForeignKey('warehouse.id'), nullable=True)
    warehouse_to_id = Column(ForeignKey('warehouse.id'), nullable=True)
    product_id = Column(ForeignKey('product.id'))
    date = Column(DateTime)

    product = relationship("Product")
    warehouse_from = relationship("Warehouse", foreign_keys=[warehouse_from_id])
    warehouse_to = relationship("Warehouse", foreign_keys=[warehouse_to_id])