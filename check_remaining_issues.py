#!/usr/bin/env python3

import sqlite3

conn = sqlite3.connect('urban_issues.db')
cursor = conn.cursor()

cursor.execute('SELECT COUNT(*) FROM issues')
total_issues = cursor.fetchone()[0]
print(f'Total remaining issues: {total_issues}')

cursor.execute('''
    SELECT i.id, i.title, u.name, u.role 
    FROM issues i 
    JOIN users u ON i.reported_by = u.id 
    ORDER BY i.id
''')
remaining_issues = cursor.fetchall()

print('\nRemaining issues:')
print('=' * 60)
for issue in remaining_issues:
    title = issue[1][:50] + "..." if len(issue[1]) > 50 else issue[1]
    print(f'ID: {issue[0]}, Title: "{title}"')
    print(f'    Created by: {issue[2]} ({issue[3]})')
    print('-' * 40)

conn.close()