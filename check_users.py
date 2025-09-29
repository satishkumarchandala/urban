#!/usr/bin/env python3

import sqlite3

# Connect to database
conn = sqlite3.connect('urban_issues.db')
cursor = conn.cursor()

print("Users and their profile completeness:")
print("=" * 50)

cursor.execute('SELECT id, email, name, phone, location FROM users')
users = cursor.fetchall()

for user in users:
    user_id, email, name, phone, location = user
    
    # Check which fields are missing
    missing_fields = []
    if not name or name.strip() == '':
        missing_fields.append('name')
    if not phone or phone.strip() == '':
        missing_fields.append('phone')
    if not location or location.strip() == '':
        missing_fields.append('location')
    
    # Determine profile status
    if missing_fields:
        status = f"INCOMPLETE - Missing: {', '.join(missing_fields)}"
    else:
        status = "COMPLETE"
    
    print(f"User ID: {user_id}")
    print(f"Email: {email}")
    print(f"Name: {name or 'NULL'}")
    print(f"Phone: {phone or 'NULL'}")
    print(f"Location: {location or 'NULL'}")
    print(f"Status: {status}")
    print("-" * 30)

conn.close()