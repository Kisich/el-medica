try:
    from supabase import create_client
    print("✅ Supabase is ready to go!")
except ImportError:
    print("❌ Still not found. Try reinstalling inside the venv.")