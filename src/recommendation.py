import heapq

class RecommendationEngine:
    def __init__(self):
        self.products = {} # HashMap: prod_id -> Product object
        self.users = {}    # HashMap: user_id -> User object

    def add_product(self, product):
        self.products[product.prod_id] = product

    def add_user(self, user):
        self.users[user.user_id] = user

    def calculate_score(self, target_product, user):
        score = 0
        
        # Base score on rating
        score += target_product.rating

        # Check against cart and purchase history categories
        user_categories = set()
        for pid in user.purchase_history.union(user.cart):
            if pid in self.products:
                user_categories.add(self.products[pid].category)
        
        # Boost score if the product matches user's preferred categories
        if target_product.category in user_categories:
            score += 5.0 

        return score

    def get_top_n_recommendations(self, user_id, n=3):
        if user_id not in self.users:
            return []

        user = self.users[user_id]
        min_heap = [] # Will store tuples of (score, target_product.prod_id)

        for prod_id, product in self.products.items():
            # Skip products already bought
            if prod_id in user.purchase_history:
                continue
                
            score = self.calculate_score(product, user)
            
            # Maintain a heap of size N to get Top N (O(P log N) time complexity)
            heapq.heappush(min_heap, (score, prod_id))
            if len(min_heap) > n:
                heapq.heappop(min_heap)

        # Extract from heap and sort descending
        top_products = []
        while min_heap:
            score, pid = heapq.heappop(min_heap)
            top_products.append((score, self.products[pid]))
            
        return top_products[::-1] # Reverse to get highest score first