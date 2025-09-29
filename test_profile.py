#!/usr/bin/env python3

import sqlite3

def get_db_connection():
    conn = sqlite3.connect('urban_issues.db')
    conn.row_factory = sqlite3.Row
    return conn

class User:
    @staticmethod
    def get_by_id(user_id):
        """Get user by ID"""
        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        conn.close()
        return dict(user) if user else None
    
    @staticmethod
    def is_profile_complete(user):
        """Check if user has completed all required profile information"""
        if not user:
            return False
        
        # Required fields for profile completion
        required_fields = ['name', 'email', 'phone', 'location']
        
        # Check if all required fields are filled and not empty
        for field in required_fields:
            value = user.get(field)
            if not value or (isinstance(value, str) and value.strip() == ''):
                return False
        
        return True
    
    @staticmethod
    def get_missing_profile_fields(user):
        """Get list of missing profile fields for a user"""
        if not user:
            return ['name', 'email', 'phone', 'location']
        
        required_fields = ['name', 'email', 'phone', 'location']
        missing_fields = []
        
        for field in required_fields:
            value = user.get(field)
            if not value or (isinstance(value, str) and value.strip() == ''):
                missing_fields.append(field)
        
        return missing_fields

# Test with a few users
print("Testing profile completion method:")
print("=" * 50)

test_users = [1, 2, 3, 4]  # Test with Admin User, satish, sudheer, Electric Admin

for user_id in test_users:
    user = User.get_by_id(user_id)
    if user:
        is_complete = User.is_profile_complete(user)
        missing_fields = User.get_missing_profile_fields(user)
        
        print(f"User ID: {user_id}")
        print(f"Name: {user.get('name', 'NULL')}")
        print(f"Email: {user.get('email', 'NULL')}")
        print(f"Phone: {user.get('phone', 'NULL')}")
        print(f"Location: {user.get('location', 'NULL')}")
        print(f"Profile Complete: {is_complete}")
        print(f"Missing Fields: {missing_fields}")
        print("-" * 30)
    else:
        print(f"User ID {user_id}: NOT FOUND")
        print("-" * 30)