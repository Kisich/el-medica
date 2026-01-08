import os
from database import Database
from dotenv import load_dotenv
load_dotenv()

def run_diagnostic():
    db = Database()
    print("--- EL MEDICA DIAGNOSTIC START ---")
    
    # 1. Test Connection
    try:
        test_fetch = db.supabase.table("flashcards").select("count", count='exact').limit(1).execute()
        print("✅ Connection to Supabase: SUCCESS")
    except Exception as e:
        print(f"❌ Connection to Supabase: FAILED - {e}")
        return

    # 2. Check for ANY data in the table
    all_data = db.supabase.table("flashcards").select("user_id").limit(5).execute()
    if all_data.data:
        print(f"✅ Table 'flashcards' is NOT empty. Found {len(all_data.data)} sample rows.")
        print(f"   Note: One User ID in DB is: {all_data.data[0]['user_id']}")
    else:
        print("❌ Table 'flashcards' is COMPLETELY EMPTY in the cloud.")

    print("--- DIAGNOSTIC END ---")

if __name__ == "__main__":
    run_diagnostic()