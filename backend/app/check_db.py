import sqlite3
import os

db_path = "./autojob.db"

if not os.path.exists(db_path):
    print(f"\n❌ Database file '{db_path}' not found! Make sure you run the pipeline first.")
    exit()

print("\n--- Connecting to autojob.db ---")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

try:
    # Fetch all records from our applications table
    cursor.execute("SELECT id, job_title, company, application_status, applied_at FROM application_records")
    rows = cursor.fetchall()
    
    if not rows:
        print("⚠️ The 'application_records' table is empty. No jobs have been approved yet!")
    else:
        print(f"📊 Found {len(rows)} record(s) inside 'application_records':\n")
        print(f"{'ID':<4} | {'JOB TITLE':<30} | {'COMPANY':<20} | {'STATUS':<10} | {'APPLIED AT'}")
        print("-" * 90)
        for row in rows:
            print(f"{row[0]:<4} | {row[1]:<30} | {row[2]:<20} | {row[3]:<10} | {row[4]}")
            
except sqlite3.OperationalError:
    print("❌ The 'application_records' table doesn't exist yet. Run the endpoints to initialize it.")
finally:
    conn.close()
    print("\n--- Connection Closed ---")