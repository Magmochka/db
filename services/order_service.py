from models.product import Product
from models.order import Order

class OrderService:
    def __init__(self, session):
        self.session = session

    def create_order(self, product_name: str, quantity: int):
        product = self.session.query(Product).filter_by(name=product_name).first()
        if not product:
            raise ValueError("Товар не знайдено")
        if product.quantity < quantity:
            raise ValueError("Недостатньо товару на складі")
        product.quantity -= quantity
        order = Order(product_name=product_name, quantity=quantity, price=product.price)
        self.session.add(order)
        self.session.commit()