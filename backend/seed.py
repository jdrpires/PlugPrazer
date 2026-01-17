import sys
import os
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import *
from app.utils.auth import hash_password
import uuid

def seed_database():
    db = SessionLocal()
    
    try:
        # Check if already seeded
        if db.query(Plan).first():
            print("Database already seeded")
            return
        
        print("Seeding database...")
        
        # Create Plans
        bronze = Plan(
            id=uuid.uuid4(),
            name="Bronze",
            monthly_price_cents=990,
            product_limit=40,
            maintenance_fee_bps=650,
            priority_rank=1
        )
        
        prata = Plan(
            id=uuid.uuid4(),
            name="Prata",
            monthly_price_cents=1490,
            product_limit=70,
            maintenance_fee_bps=595,
            priority_rank=2
        )
        
        ouro = Plan(
            id=uuid.uuid4(),
            name="Ouro",
            monthly_price_cents=1990,
            product_limit=100,
            maintenance_fee_bps=550,
            priority_rank=3
        )
        
        platinum = Plan(
            id=uuid.uuid4(),
            name="Platinum",
            monthly_price_cents=2990,
            product_limit=None,
            maintenance_fee_bps=495,
            priority_rank=4
        )
        
        db.add_all([bronze, prata, ouro, platinum])
        
        # Create Categories
        categories = [
            Category(id=uuid.uuid4(), name="Vibradores", slug="vibradores"),
            Category(id=uuid.uuid4(), name="Lingerie", slug="lingerie"),
            Category(id=uuid.uuid4(), name="Acessórios", slug="acessorios"),
            Category(id=uuid.uuid4(), name="Lubrificantes", slug="lubrificantes"),
            Category(id=uuid.uuid4(), name="Fantasias", slug="fantasias"),
        ]
        db.add_all(categories)
        
        # Create Admin User
        admin = User(
            id=uuid.uuid4(),
            name="Admin",
            email="admin@plugprazer.com",
            password_hash=hash_password("admin123"),
            role=UserRole.ADMIN,
            is_active=True,
            accepted_terms_version="1.0"
        )
        db.add(admin)
        
        # Create Test Seller
        seller = User(
            id=uuid.uuid4(),
            name="Vendedor Teste",
            email="vendedor@test.com",
            password_hash=hash_password("vendedor123"),
            role=UserRole.SELLER,
            is_active=True,
            accepted_terms_version="1.0"
        )
        db.add(seller)
        
        # Create Test Customer
        customer = User(
            id=uuid.uuid4(),
            name="Cliente Teste",
            email="cliente@test.com",
            password_hash=hash_password("cliente123"),
            role=UserRole.CUSTOMER,
            is_active=True,
            accepted_terms_version="1.0"
        )
        db.add(customer)
        
        # Admin Settings
        settings = [
            AdminSetting(
                key="highlight_per_sale_bps",
                value_json={"value": 200}  # 2%
            ),
            AdminSetting(
                key="highlight_per_sale_cap_cents",
                value_json={"value": 1000}  # R$ 10
            ),
            AdminSetting(
                key="highlight_package_bps",
                value_json={"value": 150}  # 1.5%
            ),
            AdminSetting(
                key="highlight_package_cap_cents",
                value_json={"value": 900}  # R$ 9
            ),
            AdminSetting(
                key="min_payout_cents",
                value_json={"value": 5000}  # R$ 50
            ),
            AdminSetting(
                key="carousel_items_count",
                value_json={"value": 10}
            ),
        ]
        db.add_all(settings)
        
        db.commit()
        print("Database seeded successfully!")
        print("\nTest accounts:")
        print("Admin: admin@plugprazer.com / admin123")
        print("Seller: vendedor@test.com / vendedor123")
        print("Customer: cliente@test.com / cliente123")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
