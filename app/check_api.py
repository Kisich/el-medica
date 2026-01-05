import google.generativeai as genai

# PASTE YOUR KEY HERE
genai.configure(api_key="AIzaSyCSY2OnnQNNRpv_hUSzznz6hplRvXHqudY")

try:
    # Use a newer model ID
    model = genai.GenerativeModel('gemini-2.0-flash')
    response = model.generate_content("Hello, are you online?")
    print(f"SUCCESS! AI says: {response.text}")
except Exception as e:
    print("\n--- DETAILED ERROR LOG ---")
    print(e)
    print("--------------------------\n")