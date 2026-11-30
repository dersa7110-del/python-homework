class Product:
    def __init__(self, name, price, quantity):
        if price < 0 or quantity < 0:
            raise ValueError("Цена и количество не могут быть отрицательными")

        self.name = name
        self.price = price
        self.quantity = quantity

    def show_info(self):
        print(f"Товар: {self.name}")
        print(f"Цена: {self.price} тг")
        print(f"Количество: {self.quantity}")


class Cart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"{product.name} добавлен в корзину")

    def remove_product(self, name):
        for product in self.products:
            if product.name == name:
                self.products.remove(product)
                print(f"{name} удалён из корзины")
                return

        print("Такого товара нет в корзине")

    def get_total(self):
        total = 0
        for product in self.products:
            total += product.price * product.quantity
        return total

    def show_cart(self):
        if not self.products:
            print("Корзина пуста")
            return

        for product in self.products:
            product.show_info()

        print("Итого:", self.get_total(), "тг")


# Создание товаров
product1 = Product("Телефон", 150000, 2)
product2 = Product("Наушники", 10000, 3)
product3 = Product("Ноутбук", 350000, 1)

# Создание корзины
cart = Cart()

# Добавление товаров
cart.add_product(product1)
cart.add_product(product2)
cart.add_product(product3)

# Показ корзины
cart.show_cart()

# Удаление товара
cart.remove_product("Наушники")

# Итоговая стоимость
cart.show_cart()
