class Product:
    def __init__(self, prod_id, name, category, price, rating):
        self.prod_id = prod_id
        self.name = name
        self.category = category
        self.price = price
        self.rating = rating # 1.0 to 5.0

    def __repr__(self):
        return f"{self.name} ({self.category}) - ★{self.rating}"

class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.purchase_history = set() # Set for O(1) lookups
        self.cart = set()
        self.search_history = []

    def add_to_history(self, prod_id):
        self.purchase_history.add(prod_id)

    def add_to_cart(self, prod_id):
        self.cart.add(prod_id)