from models.product import Product
from models.order import Order

class AnalyticsService:
    def __init__(self, session):
        self.session = session

    def get_products(self):
        return self.session.query(Product).all()

    def get_orders(self):
        return self.session.query(Order).all()