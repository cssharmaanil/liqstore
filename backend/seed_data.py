"""
Seed script to populate database with test data
Run this after setting up the database
"""
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import User, Product, Store, UserRole
from auth import get_password_hash
from datetime import datetime, timedelta
import os

# Create tables
Base.metadata.create_all(bind=engine)

def seed_database():
    db: Session = SessionLocal()
    
    try:
        # Create admin user
        admin_email = "admin@liquorstore.com"
        existing_admin = db.query(User).filter(User.email == admin_email).first()
        if not existing_admin:
            admin = User(
                name="Admin User",
                email=admin_email,
                hashed_password=get_password_hash("admin123"),
                date_of_birth=datetime(1990, 1, 1),
                role=UserRole.ADMIN
            )
            db.add(admin)
            print("✓ Created admin user: admin@liquorstore.com / admin123")
        else:
            print("✓ Admin user already exists")

        # Create test user
        test_email = "test@example.com"
        existing_user = db.query(User).filter(User.email == test_email).first()
        if not existing_user:
            test_user = User(
                name="Test User",
                email=test_email,
                hashed_password=get_password_hash("test123"),
                date_of_birth=datetime(1995, 5, 15),
                role=UserRole.USER
            )
            db.add(test_user)
            print("✓ Created test user: test@example.com / test123")
        else:
            print("✓ Test user already exists")

        # Create stores
        stores_data = [
            {
                "name": "Downtown Store",
                "address": "123 Main Street",
                "city": "Galleria",
                "state": "TX",
                "zip": "77001",
                "phone": "(555) 123-4567"
            },
            {
                "name": "Westside Store",
                "address": "456 Oak Avenue",
                "city": "Houston",
                "state": "TX",
                "zip": "77002",
                "phone": "(555) 234-5678"
            },
            {
                "name": "Northside Store",
                "address": "789 Pine Road",
                "city": "Dallas",
                "state": "TX",
                "zip": "75201",
                "phone": "(555) 345-6789"
            }
        ]

        for store_data in stores_data:
            existing_store = db.query(Store).filter(Store.name == store_data["name"]).first()
            if not existing_store:
                store = Store(**store_data)
                db.add(store)
                print(f"✓ Created store: {store_data['name']}")
            else:
                print(f"✓ Store already exists: {store_data['name']}")

        # Create products
        products_data = [
            # Whiskey
            {
                "name": "Premium Scotch Whiskey 12 Year",
                "description": "Aged 12 years, smooth and rich flavor with hints of oak and vanilla.",
                "price": 49.99,
                "category": "whiskey",
                "in_stock": True,
                "alcohol_content": 40.0,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1608270586621-85658b94e034?w=400"
            },
            {
                "name": "Bourbon Whiskey Reserve",
                "description": "Premium bourbon with caramel and spice notes.",
                "price": 59.99,
                "category": "whiskey",
                "in_stock": True,
                "alcohol_content": 45.0,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1608270586621-85658b94e034?w=400"
            },
            # Wine
            {
                "name": "Cabernet Sauvignon 2020",
                "description": "Full-bodied red wine with dark fruit flavors and smooth tannins.",
                "price": 24.99,
                "category": "wine",
                "in_stock": True,
                "alcohol_content": 13.5,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1510812431401-41d2bd2722f3?w=400"
            },
            {
                "name": "Chardonnay White Wine",
                "description": "Crisp and refreshing white wine with citrus notes.",
                "price": 19.99,
                "category": "wine",
                "in_stock": True,
                "alcohol_content": 12.5,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1510812431401-41d2bd2722f3?w=400"
            },
            {
                "name": "Pinot Noir Reserve",
                "description": "Elegant red wine with berry and earthy flavors.",
                "price": 29.99,
                "category": "wine",
                "in_stock": True,
                "alcohol_content": 14.0,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1510812431401-41d2bd2722f3?w=400"
            },
            # Beer
            {
                "name": "Craft IPA 6-Pack",
                "description": "Hoppy India Pale Ale with citrus and pine flavors.",
                "price": 12.99,
                "category": "beer",
                "in_stock": True,
                "alcohol_content": 6.5,
                "volume_ml": 355,
                "image_url": "https://images.unsplash.com/photo-1608270586205-53c4e0e2c0c8?w=400"
            },
            {
                "name": "Premium Lager 12-Pack",
                "description": "Smooth and crisp lager, perfect for any occasion.",
                "price": 15.99,
                "category": "beer",
                "in_stock": True,
                "alcohol_content": 5.0,
                "volume_ml": 355,
                "image_url": "https://images.unsplash.com/photo-1608270586205-53c4e0e2c0c8?w=400"
            },
            {
                "name": "Hard Seltzer Variety Pack",
                "description": "Refreshing hard seltzer in multiple flavors.",
                "price": 18.99,
                "category": "beer",
                "in_stock": True,
                "alcohol_content": 5.0,
                "volume_ml": 355,
                "image_url": "https://images.unsplash.com/photo-1608270586205-53c4e0e2c0c8?w=400"
            },
            # Vodka
            {
                "name": "Premium Vodka",
                "description": "Smooth and clean vodka, perfect for cocktails.",
                "price": 34.99,
                "category": "vodka",
                "in_stock": True,
                "alcohol_content": 40.0,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1608270586621-85658b94e034?w=400"
            },
            {
                "name": "Russian Vodka Classic",
                "description": "Traditional Russian vodka with exceptional smoothness.",
                "price": 39.99,
                "category": "vodka",
                "in_stock": True,
                "alcohol_content": 40.0,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1608270586621-85658b94e034?w=400"
            },
            # Rum
            {
                "name": "Aged Dark Rum",
                "description": "Rich and complex dark rum aged in oak barrels.",
                "price": 44.99,
                "category": "rum",
                "in_stock": True,
                "alcohol_content": 40.0,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1608270586621-85658b94e034?w=400"
            },
            {
                "name": "White Rum",
                "description": "Light and smooth white rum, ideal for mixing.",
                "price": 29.99,
                "category": "rum",
                "in_stock": True,
                "alcohol_content": 40.0,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1608270586621-85658b94e034?w=400"
            },
            # Tequila
            {
                "name": "Premium Tequila Añejo",
                "description": "Aged tequila with notes of vanilla and oak.",
                "price": 54.99,
                "category": "tequila",
                "in_stock": True,
                "alcohol_content": 40.0,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1608270586621-85658b94e034?w=400"
            },
            {
                "name": "Silver Tequila",
                "description": "Crisp and clean silver tequila, perfect for margaritas.",
                "price": 32.99,
                "category": "tequila",
                "in_stock": True,
                "alcohol_content": 40.0,
                "volume_ml": 750,
                "image_url": "https://images.unsplash.com/photo-1608270586621-85658b94e034?w=400"
            },
            # Gifts
            {
                "name": "Wine Gift Set",
                "description": "Elegant gift set with two premium wines and accessories.",
                "price": 79.99,
                "category": "gifts",
                "in_stock": True,
                "image_url": "https://images.unsplash.com/photo-1510812431401-41d2bd2722f3?w=400"
            },
            {
                "name": "Whiskey Decanter Set",
                "description": "Premium crystal decanter with matching glasses.",
                "price": 89.99,
                "category": "gifts",
                "in_stock": True,
                "image_url": "https://images.unsplash.com/photo-1608270586621-85658b94e034?w=400"
            },
        ]

        for product_data in products_data:
            existing_product = db.query(Product).filter(Product.name == product_data["name"]).first()
            if not existing_product:
                product = Product(**product_data)
                db.add(product)
                print(f"✓ Created product: {product_data['name']}")
            else:
                print(f"✓ Product already exists: {product_data['name']}")

        db.commit()
        print("\n✅ Database seeded successfully!")
        print("\nLogin credentials:")
        print("  Admin: admin@liquorstore.com / admin123")
        print("  User:  test@example.com / test123")

    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding database: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()

