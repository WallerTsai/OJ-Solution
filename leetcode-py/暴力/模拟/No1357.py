class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = 1 - discount / 100
        self.counter = 0
        self.product_to_price = dict(zip(products, prices))


    def getBill(self, product: list[int], amount: list[int]) -> float:
        d = self.product_to_price
        total = sum(d[p] * a for p, a in zip(product, amount))
        self.counter += 1
        if self.counter % self.n == 0:
            total *= self.discount
        return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)