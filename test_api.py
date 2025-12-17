
import os
from dotenv import load_dotenv, find_dotenv
from google import genai
from google.genai import types

def test_api_connection():
    print("Testing Google Gemini API Connection...")
    
    # 1. Load Environment Variables
    load_dotenv(find_dotenv())
    api_key = os.environ.get("GOOGLE_API_KEY")
    
    if not api_key:
        print("❌ Error: GOOGLE_API_KEY not found in .env file.")
        return

    print("✓ API Key found.")

    # 2. Initialize Client
    try:
        client = genai.Client(api_key=api_key)
        print("✓ Client initialized.")
    except Exception as e:
        print(f"❌ Error initializing client: {e}")
        return

    # 3. Test Generation
    try:
        print("Sending a simple 'Hello' prompt to gemini-1.5-flash...")
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents="Say 'Hello, API is working!' if you can read this.",
            config=types.GenerateContentConfig(
                max_output_tokens=50
            )
        )
        
        if response.text:
            print(f"✓ API Response: {response.text}")
            print("✓ Connection successful!")
        else:
            print("⚠️ Response received but no text found.")
            
    except Exception as e:
        print(f"❌ API Call failed: {e}")

if __name__ == "__main__":
    test_api_connection()
