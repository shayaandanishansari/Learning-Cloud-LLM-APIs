import requests
import os
from dotenv import load_dotenv

# LOAD ENV FILE
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
env_path = os.path.join(parent_dir, ".env")
load_dotenv(dotenv_path=env_path)

API_TOKEN = os.getenv("QWEN_API_KEY")
# Alibaba DashScope OpenAI-compatible endpoint
url = "https://dashscope-intl.aliyuncs.com/compatible-mode/v1/chat/completions"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_TOKEN}"  # Replace with your actual key
}

payload = {
    "messages": [
        {
            "role": "system",
            "content": "You are a test assistant."
        },
        {
            "role": "user",
            "content": "Sup bro how you doing."
        }
    ],
    "model": "qwen-turbo",  # Options: qwen-turbo, qwen-plus, qwen-max
    "stream": False,
    "temperature": 0
}

response = requests.post(url, headers=headers, json=payload)

print(response.status_code)
print(response.json())