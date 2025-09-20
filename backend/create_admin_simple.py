#!/usr/bin/env python3
"""
Simple script to create a default admin user.
Run this script from the backend directory.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal, create_tables
from app.services.user_service import UserService
from app.schemas.user import UserCreate

def create_default_admin():
    """Create the default admin user"""
    print("🍭 Creating default admin user...")
    
    # Create tables if they don't exist
    create_tables()
    
    # Get database session
    db = SessionLocal()
    user_service = UserService(db)
    
    try:
        # Check if admin user already exists
        existing_admin = user_service.get_user_by_username("admin")
        if existing_admin:
            print("❌ Admin user already exists!")
            print(f"   Username: {existing_admin.username}")
            print(f"   Email: {existing_admin.email}")
            print(f"   Is Admin: {existing_admin.is_admin}")
            return False
        
        # Create admin user
        admin_data = UserCreate(
            username="admin",
            email="admin@sweetshop.com",
            password="admin123"
        )
        
        print("Creating admin user...")
        admin_user = user_service.create_user(admin_data)
        
        # Make the user an admin
        admin_user.is_admin = True
        db.commit()
        db.refresh(admin_user)
        
        print("✅ Admin user created successfully!")
        print(f"   Username: {admin_user.username}")
        print(f"   Email: {admin_user.email}")
        print(f"   Password: admin123")
        print(f"   Is Admin: {admin_user.is_admin}")
        print("\nYou can now log in with these credentials.")
        return True
        
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        db.rollback()
        return False
    finally:
        db.close()

if __name__ == "__main__":
    create_default_admin()
