class Store:
    def __init__(self):
        
        self.products = {
            1: {"name": "Ноутбук", "price": 75000, "stock": 5},
            2: {"name": "Смартфон", "price": 45000, "stock": 10},
            3: {"name": "Наушники", "price": 5000, "stock": 15},
            4: {"name": "Клавиатура", "price": 3500, "stock": 8},
        }
        
        self.cart = {}

    def show_products(self):
        print("\n--- Каталог товаров ---")
        for pid, info in self.products.items():
            print(f"{pid}. {info['name']} — {info['price']} руб. (В наличии: {info['stock']} шт.)")

    def add_to_cart(self, pid, qty):
        if pid not in self.products:
            print("Товар с таким номером не найден.")
            return
        if qty <= 0:
            print("Количество должно быть больше нуля.")
            return

        current_in_cart = self.cart.get(pid, 0)
        if current_in_cart + qty > self.products[pid]["stock"]:
            print(f"Недостаточно товара на складе. Доступно: {self.products[pid]['stock'] - current_in_cart} шт.")
            return

        self.cart[pid] = current_in_cart + qty
        print(f"Добавлено: {self.products[pid]['name']} ({qty} шт.)")

    def show_cart(self):
        print("\n--- Ваша корзина ---")
        if not self.cart:
            print("Корзина пуста.")
            return 0

        total = 0
        for pid, qty in self.cart.items():
            item = self.products[pid]
            cost = item["price"] * qty
            total += cost
            print(f"- {item['name']}: {qty} шт. x {item['price']} руб. = {cost} руб.")
        print(f"Итого к оплате: {total} руб.")
        return total

    def checkout(self):
        total = self.show_cart()
        if total == 0:
            return

        confirm = input("\nОформить заказ? (да/нет): ").strip().lower()
        if confirm == "да":
            for pid, qty in self.cart.items():
                self.products[pid]["stock"] -= qty
            self.cart.clear()
            print("Спасибо за покупку! Заказ успешно оформлен.")
        else:
            print("Оформление отменено.")


def main():
    store = Store()

    while True:
        print("\n=== МЕНЮ МАГАЗИНА ===")
        print("1. Показать товары")
        print("2. Добавить товар в корзину")
        print("3. Посмотреть корзину")
        print("4. Оформить заказ")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            store.show_products()
        elif choice == "2":
            store.show_products()
            try:
                pid = int(input("Введите номер товара: "))
                qty = int(input("Введите количество: "))
                store.add_to_cart(pid, qty)
            except ValueError:
                print("Ошибка: введите целое число.")
        elif choice == "3":
            store.show_cart()
        elif choice == "4":
            store.checkout()
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Неверный выбор, попробуйте снова.")


if __name__ == "__main__":
    main()