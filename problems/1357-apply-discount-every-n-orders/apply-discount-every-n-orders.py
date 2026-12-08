class Cashier:
    # Złożoność: konstruktor O(len(products)), getBill O(len(product)),
    # pamięć O(len(products))

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_of = dict(zip(products, prices))  # zip() łączy w krotki
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        total = sum(self.price_of[item] * count for item, count in zip(product, amount))

        # co n-ty klient dostaje zniżkę
        if self.customers % self.n == 0:
            total = total * (100 - self.discount) / 100

        return total