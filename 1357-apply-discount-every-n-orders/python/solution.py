class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.items = {}
        for prod , price in zip(products,prices):
            self.items[prod]=price
        self.n = n
        self.discount = discount
        self.customer_number = 0
    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_number +=1
        total = 0.0
        for prod,am in zip(product,amount):
            total += self.items[prod]*am
        if self.customer_number%self.n ==0:
            total -= (total*self.discount/100)
        return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)