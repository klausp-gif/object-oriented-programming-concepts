class Product:
    next_id = 0
    def __init__(self, description, price):
        self.description = description
        self.id_num = Product.next_id
        Product.next_id += 1
        self.price = price

    def __str__(self):
        return f'{self.description} ({self.id_num}) @ {self.price}'

pc = Product('PC', 199.95)
print(pc)