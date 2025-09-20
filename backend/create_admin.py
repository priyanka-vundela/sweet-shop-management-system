#!/usr/bin/env python3
"""
Script to create an admin user for the Sweet Shop application.
Run this script from the backend directory.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal, create_tables
from app.services.user_service import UserService
from app.schemas.user import UserCreate
from app.models.user import User

def create_admin_user():
    """Create an admin user"""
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
            return
        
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
        
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        db.rollback()
    finally:
        db.close()

def create_custom_admin():
    """Create a custom admin user with user input"""
    # Create tables if they don't exist
    create_tables()
    
    # Get database session
    db = SessionLocal()
    user_service = UserService(db)
    
    try:
        print("\n=== Create Custom Admin User ===")
        username = input("Enter username: ").strip()
        email = input("Enter email: ").strip()
        password = input("Enter password: ").strip()
        
        if not username or not email or not password:
            print("❌ All fields are required!")
            return
        
        # Check if user already exists
        existing_user = user_service.get_user_by_username(username)
        if existing_user:
            print(f"❌ User '{username}' already exists!")
            return
        
        # Create admin user
        admin_data = UserCreate(
            username=username,
            email=email,
            password=password
        )
        
        print("Creating admin user...")
        admin_user = user_service.create_user(admin_data)
        
        # Make the user an admin
        admin_user.is_admin = True
        db.commit()
        db.refresh(admin_user)
        
        print("✅ Custom admin user created successfully!")
        print(f"   Username: {admin_user.username}")
        print(f"   Email: {admin_user.email}")
        print(f"   Is Admin: {admin_user.is_admin}")
        
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        db.rollback()
    finally:
        db.close()

def list_users():
    """List all users in the database"""
    db = SessionLocal()
    try:
        users = db.query(User).all()
        if not users:
            print("No users found in the database.")
            return
        
        print("\n=== All Users ===")
        for user in users:
            admin_status = "👑 Admin" if user.is_admin else "👤 User"
            print(f"{admin_status} | {user.username} | {user.email}")
            
    except Exception as e:
        print(f"❌ Error listing users: {e}")
    finally:
        db.close()

def make_user_admin():
    """Make an existing user an admin"""
    db = SessionLocal()
    try:
        print("\n=== Make User Admin ===")
        username = input("Enter username to make admin: ").strip()
        
        if not username:
            print("❌ Username is required!")
            return
        
        user = user_service.get_user_by_username(username)
        if not user:
            print(f"❌ User '{username}' not found!")
            return
        
        if user.is_admin:
            print(f"❌ User '{username}' is already an admin!")
            return
        
        user.is_admin = True
        db.commit()
        db.refresh(user)
        
        print(f"✅ User '{username}' is now an admin!")
        
    except Exception as e:
        print(f"❌ Error making user admin: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("🍭 Sweet Shop Admin User Creator")
    print("=" * 40)
    
    while True:
        print("\nChoose an option:")
        print("1. Create default admin user (admin/admin123)")
        print("2. Create custom admin user")
        print("3. List all users")
        print("4. Make existing user admin")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            create_admin_user()
        elif choice == "2":
            create_custom_admin()
        elif choice == "3":
            list_users()
        elif choice == "4":
            make_user_admin()
        elif choice == "5":
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice. Please enter 1-5.")
