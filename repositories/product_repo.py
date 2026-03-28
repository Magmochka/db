from models.product import Product

class ProductRepository:
    def __init__(self, session):
        self.session = session

    def get_by_name(self, name: str):
        return self.session.query(Product).filter_by(name=name).first()

    def get_all(self):
        return self.session.query(Product).all()

    def add(self, product: Product):
        self.session.add(product)

    def commit(self):
        self.session.commit()