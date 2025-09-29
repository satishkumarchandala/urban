#!/usr/bin/env python3

import sqlite3

conn = sqlite3.connect('urban_issues.db')
cursor = conn.cursor()

print('Admin users:')
print('=' * 50)
cursor.execute('SELECT id, name, email, role FROM users WHERE role LIKE "%admin%"')
admins = cursor.fetchall()
for admin in admins:
    print(f'ID: {admin[0]}, Name: {admin[1]}, Email: {admin[2]}, Role: {admin[3]}')

print('\nIssues created by admin users:')
print('=' * 50)
cursor.execute('''
    SELECT i.id, i.title, i.category, u.name, u.email, u.role 
    FROM issues i 
    JOIN users u ON i.reported_by = u.id 
    WHERE u.role LIKE "%admin%"
    ORDER BY i.id
''')
admin_issues = cursor.fetchall()

if admin_issues:
    for issue in admin_issues:
        print(f'Issue ID: {issue[0]}, Title: "{issue[1]}", Category: {issue[2]}')
        print(f'Created by: {issue[3]} ({issue[4]}) - Role: {issue[5]}')
        print('-' * 30)
    print(f'\nTotal issues created by admin users: {len(admin_issues)}')
else:
    print('No issues found created by admin users')

conn.close()