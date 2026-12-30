from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    name: str
    price: int

    def taxed(self):
        return self.price * 110 // 100

    def discount(self, percent):
        return self.price * (100 - percent) // 100


apple = Order("apple", 1200)
print(apple.taxed())
print(apple.discount(10))
print(apple.price)
