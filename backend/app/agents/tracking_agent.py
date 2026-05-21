from app.core.database import SessionLocal
from app.models.db_models import ApplicationRecord

def update_dashboard(state: dict) -> dict:
    print("--- [Agent 4] Saving to Database Tracker ---")
    results = state.get("application_results", [])
    
    if not results:
        print("Agent 4: No new applications to save.")
        return {"application_results": results}

    # Open a local database session
    db = SessionLocal()
    
    try:
        saved_count = 0
        for res in results:
            # Create a new database row for each applied job
            db_record = ApplicationRecord(
                job_id=res["job_id"],
                job_title=res["job_title"],
                company=res["company"],
                application_status=res["application_status"],
                applied_at=res["applied_at"],
                cover_letter=res["cover_letter"]
            )
            db.add(db_record)
            saved_count += 1
            
        # Commit the transaction to save the records permanently
        db.commit()
        print(f"--- [Agent 4] Successfully saved {saved_count} records to SQLite Database ---")
        
    except Exception as e:
        print(f"Agent 4 Database Error: {e}")
        db.rollback()
    finally:
        db.close()
        
    return {"application_results": results}