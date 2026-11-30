# O(N) space, O(N) time for setup, O(M) time query, N is the length of products, M is length of each query product
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.customerCount = 0
        self.n = n
        self.discount = discount
        self.productPrice = dict()
        for i in range(len(products)):
            self.productPrice[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        discounted = False
        self.customerCount += 1
        if self.customerCount % self.n == 0:
            discounted = True
        total = 0
        for i in range(len(product)):
            total += amount[i] * self.productPrice[product[i]]
        if discounted:
            return total * ((100 - self.discount) / 100)
        else:
            return float(total)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
