import os
from dotenv import load_dotenv

def test_environment():
    print("=== AI Flashcard Generator Setup Verification ===")
    
    # 1. Load the env file
    if not os.path.exists(".env"):
        print("❌ Error: .env file not found! Please duplicate .env.example and rename it to .env")
        return
        
    load_dotenv()
    print("✅ Found and loaded .env file.")
    
    # 2. Check libraries
    try:
        import google.genai as gemini
        print("✅ google-genai library is installed successfully.")
    except ImportError:
        print("❌ Error: google-genai is NOT installed. Run 'pip install -r requirements.txt'")
        
    try:
        import pymongo
        print("✅ pymongo library is installed successfully.")
    except ImportError:
        print("❌ Error: pymongo is NOT installed. Run 'pip install -r requirements.txt'")

    # 3. Check environment variables
    gemini_key = os.getenv("GEMINI_API_KEY")
    mongo_uri = os.getenv("MONGO_URI")
    
    if gemini_key and gemini_key != "your_gemini_api_key_here":
        print(f"✅ GEMINI_API_KEY is configured (starts with: '{gemini_key[:6]}...')")
    else:
        print("❌ GEMINI_API_KEY is missing or has placeholder value in .env")
        
    if mongo_uri and mongo_uri != "mongodb+srv://<username>:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority":
        print("✅ MONGO_URI is configured.")
    else:
        print("❌ MONGO_URI is missing or has placeholder value in .env")

if __name__ == "__main__":
    test_environment()
