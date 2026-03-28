from database import SessionLocal, Base, engine
from services.stock_service import StockService
from services.order_service import OrderService
from services.analytics_service import AnalyticsService

# створюємо таблиці
Base.metadata.create_all(bind=engine)

def main():
    session = SessionLocal()
    stock = StockService(session)
    order = OrderService(session)
    analytics = AnalyticsService(session)

    while True:
        print("\n=== MENU ===")
        print("1) Додати товар на склад")
        print("2) Створити замовлення")
        print("3) Показати товари")
        print("4) Показати замовлення")
        print("5) Вихід")

        choice = input("Вибір: ").strip()

        try:
            if choice == "1":
                name = input("Назва товару: ").strip()
                qty = int(input("Кількість: "))
                price = float(input("Ціна: "))
                stock.add_stock(name, qty, price)
                print("✅ Товар додано на склад")

            elif choice == "2":
                name = input("Назва товару: ").strip()
                qty = int(input("Кількість: "))
                order.create_order(name, qty)
                print("✅ Замовлення створено")

            elif choice == "3":
                products = stock.get_products()
                if not products:
                    print("Склад порожній")
                for p in products:
                    print(f"{p.id} | {p.name} | Кількість: {p.quantity} | Ціна: {p.price}")

            elif choice == "4":
                orders = analytics.get_orders()
                if not orders:
                    print("Замовлень немає")
                for o in orders:
                    print(f"{o.id} | {o.product_name} | Кількість: {o.quantity} | Ціна за одиницю: {o.price}")

            elif choice == "5":
                break

            else:
                print("❌ Невірний вибір")

        except Exception as e:
            print(f"⚠ Помилка: {e}")

    session.close()

if __name__ == "__main__":
    main()