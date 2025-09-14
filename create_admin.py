#!/usr/bin/env python3
"""
Admin user creation script for Certificate Manager
"""

import os
from config import Config
from models import DatabaseManager

def create_admin_user():
    """Create an admin user for the application"""
    
    # Validate configuration
    Config.validate_config()
    
    print("=" * 60)
    print("🏆 Certificate Manager - Admin User Creation")
    print("=" * 60)
    
    # Admin user details
    admin_username = "admin"
    admin_email = "admin@example.com"
    admin_password = "admin123"
    
    print(f"Username: {admin_username}")
    print(f"Email: {admin_email}")
    print(f"Password: {admin_password}")
    print("=" * 60)
    
    try:
        # Check if admin user already exists
        if DatabaseManager.check_user_exists(admin_username, admin_email):
            print("⚠️  Admin user already exists!")
            print("You can login with the credentials above.")
            return
        
        # Create admin user
        user = DatabaseManager.create_user(admin_username, admin_email, admin_password, role='admin')
        
        if user:
            print("✅ Admin user created successfully!")
            print("You can now login with the credentials above.")
        else:
            print("❌ Failed to create admin user!")
            print("Make sure your Supabase tables are created and accessible")
            
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        print("Make sure your Supabase tables are created and accessible")

if __name__ == "__main__":
    create_admin_user()
