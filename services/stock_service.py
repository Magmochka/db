from models.product import Product

class StockService:
    def __init__(self, session):
        self.session = session

    def add_stock(self, name: str, quantity: int, price: float):
        product = self.session.query(Product).filter_by(name=name).first()
        if not product:
            product = Product(name=name, quantity=quantity, price=price)
            self.session.add(product)
        else:
            product.quantity += quantity
            product.price = price  # оновлюємо ціну
        self.session.commit()

    def get_products(self):
        return self.session.query(Product).all()