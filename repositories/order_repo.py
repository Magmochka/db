from models.order import Order

class OrderRepository:
    def __init__(self, session):
        self.session = session

    def add(self, order: Order):
        self.session.add(order)

    def get_all(self):
        return self.session.query(Order).all()

    def commit(self):
        self.session.commit()