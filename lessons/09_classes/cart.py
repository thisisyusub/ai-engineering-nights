from dataclasses import dataclass

@dataclass
class CartItem:
    name: str
    price: float
    quantity: int = 1

    def total(self) -> float:
        return self.price * self.quantity

class Cart:
    def __init__(self, limit: float):
        self.limit = limit
        self._items: list[CartItem] = []

    def add(self, item: CartItem) -> None:
        if(item.quantity <= 0):
            raise ValueError('quantity must be positive')
        self._items.append(item)

    def total(self) -> float:
        total: float = 0
        for item in self._items:
            total += item.total()
        return total

    def names(self) -> list[str]:
        return [item.name for item in self._items]

    def is_over_limit(self) -> bool:
        return self.total() > self.limit
