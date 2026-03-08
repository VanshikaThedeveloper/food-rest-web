import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

menu_items = [
    # Appetizers
    {
        "id": "app-1",
        "name": "Bruschetta Trio",
        "description": "Three varieties of toasted bread with fresh tomatoes, mozzarella, and pesto",
        "price": 8.99,
        "category": "appetizers",
        "image": "https://images.unsplash.com/photo-1567496295302-b8dbdbcd2913",
        "available": True
    },
    {
        "id": "app-2",
        "name": "Crispy Calamari",
        "description": "Lightly fried squid rings served with marinara sauce",
        "price": 12.99,
        "category": "appetizers",
        "image": "https://images.unsplash.com/photo-1599487488170-d11ec9c172f0",
        "available": True
    },
    {
        "id": "app-3",
        "name": "Mozzarella Sticks",
        "description": "Golden fried mozzarella served with tangy dipping sauce",
        "price": 7.99,
        "category": "appetizers",
        "image": "https://images.unsplash.com/photo-1531749668029-2db88e4276c7",
        "available": True
    },
    {
        "id": "app-4",
        "name": "Caesar Salad",
        "description": "Crisp romaine lettuce with parmesan, croutons and Caesar dressing",
        "price": 9.99,
        "category": "appetizers",
        "image": "https://images.unsplash.com/photo-1546793665-c74683f339c1",
        "available": True
    },
    
    # Main Course
    {
        "id": "main-1",
        "name": "Grilled Ribeye Steak",
        "description": "12oz premium ribeye with garlic butter, served with mashed potatoes",
        "price": 28.99,
        "category": "mains",
        "image": "https://images.unsplash.com/photo-1550367363-ea12860cc124",
        "available": True
    },
    {
        "id": "main-2",
        "name": "Chicken Alfredo Pasta",
        "description": "Creamy alfredo sauce with grilled chicken over fettuccine",
        "price": 16.99,
        "category": "mains",
        "image": "https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9",
        "available": True
    },
    {
        "id": "main-3",
        "name": "Margherita Pizza",
        "description": "Classic pizza with fresh mozzarella, tomatoes, and basil",
        "price": 14.99,
        "category": "mains",
        "image": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002",
        "available": True
    },
    {
        "id": "main-4",
        "name": "Grilled Salmon",
        "description": "Fresh Atlantic salmon with lemon butter sauce and vegetables",
        "price": 22.99,
        "category": "mains",
        "image": "https://images.unsplash.com/photo-1467003909585-2f8a72700288",
        "available": True
    },
    {
        "id": "main-5",
        "name": "BBQ Burger",
        "description": "Juicy beef patty with cheddar, bacon, BBQ sauce, lettuce and tomato",
        "price": 13.99,
        "category": "mains",
        "image": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd",
        "available": True
    },
    {
        "id": "main-6",
        "name": "Vegetable Curry",
        "description": "Spiced mixed vegetables in coconut curry sauce with basmati rice",
        "price": 12.99,
        "category": "mains",
        "image": "https://images.unsplash.com/photo-1585937421612-70a008356fbe",
        "available": True
    },
    
    # Desserts
    {
        "id": "dessert-1",
        "name": "Chocolate Lava Cake",
        "description": "Warm chocolate cake with a molten center, served with vanilla ice cream",
        "price": 7.99,
        "category": "desserts",
        "image": "https://images.unsplash.com/photo-1624353365286-3f8d62daad51",
        "available": True
    },
    {
        "id": "dessert-2",
        "name": "New York Cheesecake",
        "description": "Classic creamy cheesecake with berry compote",
        "price": 6.99,
        "category": "desserts",
        "image": "https://images.unsplash.com/photo-1533134242443-d4fd215305ad",
        "available": True
    },
    {
        "id": "dessert-3",
        "name": "Tiramisu",
        "description": "Italian classic with coffee-soaked ladyfingers and mascarpone",
        "price": 8.99,
        "category": "desserts",
        "image": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9",
        "available": True
    },
    
    # Beverages
    {
        "id": "bev-1",
        "name": "Fresh Lemonade",
        "description": "Homemade lemonade with fresh lemons and mint",
        "price": 3.99,
        "category": "beverages",
        "image": "https://images.unsplash.com/photo-1523677011781-c91d1bbe2f9f",
        "available": True
    },
    {
        "id": "bev-2",
        "name": "Iced Coffee",
        "description": "Cold brew coffee served over ice with milk",
        "price": 4.99,
        "category": "beverages",
        "image": "https://images.unsplash.com/photo-1517487881594-2787fef5ebf7",
        "available": True
    },
    {
        "id": "bev-3",
        "name": "Mango Smoothie",
        "description": "Fresh mango blended with yogurt and honey",
        "price": 5.99,
        "category": "beverages",
        "image": "https://images.unsplash.com/photo-1622597467836-f3285f2131b8",
        "available": True
    },
    {
        "id": "bev-4",
        "name": "Classic Coke",
        "description": "Chilled Coca-Cola",
        "price": 2.49,
        "category": "beverages",
        "image": "https://images.unsplash.com/photo-1554866585-cd94860890b7",
        "available": True
    }
]

async def seed_menu():
    # Clear existing menu items
    await db.menu_items.delete_many({})
    
    # Insert new menu items
    if menu_items:
        await db.menu_items.insert_many(menu_items)
        print(f"Successfully seeded {len(menu_items)} menu items")
    else:
        print("No menu items to seed")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(seed_menu())
