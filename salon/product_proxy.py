class ProductProxy:
    def __init__(self, product):
        self.product = product

    def can_sell(self, quantity):
        return self.product.quantity >= quantity

    def sell(self, quantity):
        if not self.can_sell(quantity):
            raise ValueError("Недостатньо товару на складі")
        self.product.quantity -= quantity
