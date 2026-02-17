import requests
import os
from dotenv import load_dotenv

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
env_path = os.path.join(parent_dir, ".env")
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("OPEN_ROUTER_API_KEY")

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}"  # Replace with your key
}

payload = {
    "messages": [
        {
            "role": "system",
            "content": "You are a test assistant."
        },
        {
            "role": "user",
            "content": "No way this is actually working Lessgo"
        }
    ],
    "model": "arcee-ai/trinity-large-preview:free",
    "stream": False,
    "temperature": 0
}

response = requests.post(url, headers=headers, json=payload)

print(response.status_code)
print(response.json())