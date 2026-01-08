import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

class Database:
    def __init__(self):
        url: str = os.getenv("SUPABASE_URL")
        key: str = os.getenv("SUPABASE_KEY")
        if not url or not key:
            self.supabase = None
        else:
            self.supabase: Client = create_client(url, key)

    def validate_user(self, email, password):
        try:
            # Note: sign_in_with_password is the correct method for modern supabase-py
            response = self.supabase.auth.sign_in_with_password({"email": email, "password": password})
            return response.user
        except Exception as e:
            print(f"Login Failed: {e}")
            return None

    def add_flashcard(self, user_id, question, answer):
        try:
            data = {"user_id": user_id, "question": question, "answer": answer, "is_mastered": False}
            self.supabase.table("flashcards").insert(data).execute()
        except Exception as e:
            print(f"Insert Error: {e}")

    def get_flashcards(self, user_id):
        try:
            res = self.supabase.table("flashcards").select("*").eq("user_id", user_id).execute()
            return res.data
        except Exception as e:
            print(f"Fetch Error: {e}")
            return []

    def mark_card_mastered(self, card_id): 
        """Updates mastery status using the unique row ID."""
        try:
            self.supabase.table("flashcards")\
                .update({"is_mastered": True})\
                .eq("id", card_id)\
                .execute()
        except Exception as e:
            print(f"Database Error (Update): {e}")