from src.models import Product, User
from src.recommendation import RecommendationEngine

def setup_mock_data(engine):
    # Mock Products
    products_data = [
        ("P1", "English Willow Cricket Bat", "Sports", 120.0, 4.8),
        ("P2", "Leather Cricket Ball", "Sports", 15.0, 4.5),
        ("P3", "Wireless Mouse", "Electronics", 25.0, 4.2),
        ("P4", "Mechanical Keyboard", "Electronics", 80.0, 4.7),
        ("P5", "Batting Gloves", "Sports", 30.0, 4.6),
        ("P6", "Laptop Stand", "Electronics", 45.0, 4.1),
        ("P7", "Running Shoes", "Apparel", 60.0, 4.4)
    ]
    for p in products_data:
        engine.add_product(Product(*p))

    # Mock User updated to Yash
    user1 = User("U1", "Yash")
    # User bought a bat and has a mouse in the cart
    user1.add_to_history("P1") 
    user1.add_to_cart("P3")
    engine.add_user(user1)

def main():
    engine = RecommendationEngine()
    setup_mock_data(engine)
    
    print("=======================================")
    print("  E-COMMERCE RECOMMENDATION ENGINE CLI ")
    print("=======================================")
    
    user_id = "U1"
    print(f"\nAnalyzing data for User: {engine.users[user_id].name}")
    print(f"Purchased IDs: {engine.users[user_id].purchase_history}")
    print(f"Cart IDs: {engine.users[user_id].cart}")
    
    print("\n[+] Generating Top 3 Recommendations...")
    recommendations = engine.get_top_n_recommendations(user_id, n=3)
    
    print("\n--- RECOMMENDED FOR YOU ---")
    for rank, (score, product) in enumerate(recommendations, 1):
        print(f"{rank}. {product.name} | Category: {product.category} | Match Score: {score:.1f}")

    # Write to output file
    with open("outputs/recommendation_report.txt", "w") as f:
        f.write("Recommendation Report\n")
        for rank, (score, product) in enumerate(recommendations, 1):
            f.write(f"{rank}. {product.name} (Score: {score:.1f})\n")
    print("\n[i] Report saved to outputs/recommendation_report.txt")

if __name__ == "__main__":
    main()