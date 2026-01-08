import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key:
            genai.configure(api_key=api_key)
            # We use a system instruction to force structured output
            self.model = genai.GenerativeModel(
                model_name='gemini-1.5-flash',
                system_instruction="You are a medical study assistant. Always provide flashcards in the format: Q: [Question] A: [Answer] ---"
            )
        else:
            self.model = None

    def ask_ai(self, prompt):
        if not self.model: return "API Key Missing"
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"AI Error: {str(e)}"