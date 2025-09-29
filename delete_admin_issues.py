#!/usr/bin/env python3

import sqlite3

def delete_admin_issues():
    conn = sqlite3.connect('urban_issues.db')
    cursor = conn.cursor()
    
    # First, get the issue IDs created by admin users
    cursor.execute('''
        SELECT i.id 
        FROM issues i 
        JOIN users u ON i.reported_by = u.id 
        WHERE u.role LIKE "%admin%"
    ''')
    admin_issue_ids = [row[0] for row in cursor.fetchall()]
    
    if not admin_issue_ids:
        print("No issues found created by admin users.")
        conn.close()
        return
    
    print(f"Found {len(admin_issue_ids)} issues created by admin users: {admin_issue_ids}")
    
    # Check for related records that need to be deleted
    print("\nChecking for related records...")
    
    # Check comments on these issues
    placeholders = ','.join(['?' for _ in admin_issue_ids])
    cursor.execute(f'SELECT COUNT(*) FROM comments WHERE issue_id IN ({placeholders})', admin_issue_ids)
    comment_count = cursor.fetchone()[0]
    print(f"Comments to be deleted: {comment_count}")
    
    # Check upvotes on these issues (if upvotes table exists)
    try:
        cursor.execute(f'SELECT COUNT(*) FROM upvotes WHERE issue_id IN ({placeholders})', admin_issue_ids)
        upvote_count = cursor.fetchone()[0]
        print(f"Upvotes to be deleted: {upvote_count}")
    except sqlite3.OperationalError:
        print("Upvotes table doesn't exist or no upvotes found")
        upvote_count = 0
    
    # Confirm deletion
    total_records = len(admin_issue_ids) + comment_count + upvote_count
    print(f"\nTotal records to be deleted: {total_records}")
    print("This will permanently delete:")
    print(f"- {len(admin_issue_ids)} issues")
    print(f"- {comment_count} comments")
    if upvote_count > 0:
        print(f"- {upvote_count} upvotes")
    
    proceed = input("\nDo you want to proceed? (yes/no): ").lower().strip()
    
    if proceed in ['yes', 'y']:
        try:
            # Delete related records first
            if comment_count > 0:
                cursor.execute(f'DELETE FROM comments WHERE issue_id IN ({placeholders})', admin_issue_ids)
                print(f"Deleted {comment_count} comments")
            
            if upvote_count > 0:
                cursor.execute(f'DELETE FROM upvotes WHERE issue_id IN ({placeholders})', admin_issue_ids)
                print(f"Deleted {upvote_count} upvotes")
            
            # Delete the issues
            cursor.execute(f'DELETE FROM issues WHERE id IN ({placeholders})', admin_issue_ids)
            print(f"Deleted {len(admin_issue_ids)} issues")
            
            # Commit the changes
            conn.commit()
            print("\nAll admin-created issues and related records have been successfully deleted!")
            
        except Exception as e:
            conn.rollback()
            print(f"Error occurred: {e}")
            print("Changes have been rolled back.")
    
    else:
        print("Operation cancelled.")
    
    conn.close()

if __name__ == "__main__":
    delete_admin_issues()