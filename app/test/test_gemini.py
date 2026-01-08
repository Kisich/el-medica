import sys
import os
# This line allows the test to "see" ai_logic.py in the parent folder
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai_logic import AIService

def test_ai():
    print("🤖 Testing Gemini Connection...")
    try:
        service = AIService()
        prompt = "Explain the difference between Type 1 and Type 2 Diabetes in one sentence."
        response = service.ask_ai(prompt)
        
        print("\n--- GEMINI RESPONSE ---")
        print(response)
        print("------------------------")
        print("\n✅ AI Logic is working perfectly!")
        
    except Exception as e:
        print(f"\n❌ AI Test Failed: {e}")

if __name__ == "__main__":
    test_ai()