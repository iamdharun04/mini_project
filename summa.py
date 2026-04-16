from google import genai

# 1. Setup the Client
# Replace with your actual key
client = genai.Client(api_key="AIzaSyD0c4MBvJeT3-DIsQAljdxDwTE-bCz-G7s")

# 2. Test the connection
try:
    print("Testing connection to Gemini using new SDK...")
    
    # In the new SDK, we use models.generate
    response = client.models.generate_content(
        model="gemini-2.0-flash", # Using the latest 2026 stable flash model
        contents="Say 'System Online' if you can read this."
    )
    
    print(f"Response: {response.text}")
    print("\n✅ Success! The new SDK is connected.")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("Check if your API key is correct and you have an active internet connection.")