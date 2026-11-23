class ProductOfNumbers:
    def __init__(self):
        self.pre_prod = [1]

    def add(self, num: int) -> None:
        if num != 0:
            self.pre_prod.append(self.pre_prod[-1] * num)
        else:
            self.pre_prod = [1]

    def getProduct(self, k: int) -> int:
        if len(self.pre_prod) <= k:
            return 0
        return self.pre_prod[-1] // self.pre_prod[-1 - k]

