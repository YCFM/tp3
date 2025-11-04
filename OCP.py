class Discount:
    def __init__(self, price):
        self.price = price

    def apply_discount(self):
        return self.price


class VIPDiscount(Discount):
    def apply_discount(self):
        return self.price * 0.8  # 20% off


class FirstTimeDiscount(Discount):
    def apply_discount(self):
        return self.price * 0.9  # 10% off


if __name__ == '__main__':
    price = 1000
    print(f"Original price: {price}")
    print(f"VIP Discount price: {VIPDiscount(price).apply_discount()}")
    print(f"First time Discount price: {FirstTimeDiscount(price).apply_discount()}")
