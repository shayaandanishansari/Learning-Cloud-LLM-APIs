import requests
import os
from dotenv import load_dotenv

# LOAD ENV FILE
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
env_path = os.path.join(parent_dir, ".env")
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("GROK_API_TOKEN")

url = "https://api.x.ai/v1/chat/completions"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}"
}

payload = {
    "messages": [
        {
            "role": "system",
            "content": "You are a test assistant."
        },
        {
            "role": "user",
            "content": "Testing. Just say hi and hello world and nothing else."
        }
    ],
    "model": "grok-4-latest",
    "stream": False,
    "temperature": 0
}

response = requests.post(url, headers=headers, json=payload)

print(response.status_code)
print(response.json())
