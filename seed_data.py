from database import SessionLocal
from models.supplier import Supplier
from models.category import Category
from models.product import Product
from models.warehouse import Warehouse
from models.customer import Customer
from models.order import Order, OrderItem
from datetime import datetime

session = SessionLocal()

# --- Постачальники ---
supplier1 = Supplier(name="Best Supplier", contact="123456", rating=4.5)
supplier2 = Supplier(name="Super Supplier", contact="987654", rating=4.8)
session.add_all([supplier1, supplier2])
session.commit()

# --- Категорії ---
cat1 = Category(name="Electronics")
cat2 = Category(name="Smartphones", parent=cat1)
session.add_all([cat1, cat2])
session.commit()

# --- Продукти ---
prod1 = Product(name="iPhone 14", price=1000, supplier=supplier1, category=cat2)
prod2 = Product(name="Samsung Galaxy S23", price=900, supplier=supplier2, category=cat2)
session.add_all([prod1, prod2])
session.commit()

# --- Склади ---
wh1 = Warehouse(name="Warehouse A", location="Kyiv", capacity=100)
wh2 = Warehouse(name="Warehouse B", location="Lviv", capacity=50)
session.add_all([wh1, wh2])
session.commit()

# --- Клієнти ---
cust1 = Customer(name="Ivan Ivanov", city="Kyiv")
cust2 = Customer(name="Olena Petrenko", city="Lviv")
session.add_all([cust1, cust2])
session.commit()

# --- Замовлення ---
order1 = Order(customer=cust1, date=datetime.now())
order_item1 = OrderItem(order=order1, product=prod1, quantity=2, price_at_order=prod1.price)
order_item2 = OrderItem(order=order1, product=prod2, quantity=1, price_at_order=prod2.price)

order2 = Order(customer=cust2, date=datetime.now())
order_item3 = OrderItem(order=order2, product=prod2, quantity=3, price_at_order=prod2.price)

session.add_all([order1, order2])
session.commit()

print("Дані успішно додані!")