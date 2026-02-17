import os
import requests
from dotenv import load_dotenv

# LOAD ENV FILE
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
env_path = os.path.join(parent_dir, ".env")
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("gemini_api_key")
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent?key={API_KEY}"

headers = {
    "Content-Type": "application/json"
}

payload = {
    "contents": [
        {
            "role": "user",
            "parts": [
                {
                    "text": "You are a test assistant.\n\nTesting. Just say hi and hello world and nothing else."
                }
            ]
        }
    ],
    "generationConfig": {
        "temperature": 0
    }
}

response = requests.post(url, headers=headers, json=payload)

print("Status:", response.status_code)

data = response.json()
print("Raw response:", data)

# Extract text safely
try:
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    print("\nModel output:")
    print(text)
except Exception:
    print("\nCould not parse model output.")
