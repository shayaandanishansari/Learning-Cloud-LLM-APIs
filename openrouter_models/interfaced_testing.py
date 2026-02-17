import requests
import json
import os
from dotenv import load_dotenv

# =========================
# CONFIG (Load from Parent Folder)
# =========================
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
env_path = os.path.join(parent_dir, ".env")

load_dotenv(dotenv_path=env_path)

API_TOKEN = os.getenv("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# 🚀 Default to a FREE 70B model
MODEL = "arcee-ai/trinity-large-preview:free"

if not API_TOKEN:
    print("❌ Error: OPENROUTER_API_KEY not found in parent/.env")
    exit()

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json",
    # Optional: Helps OpenRouter rank your app (not required for testing)
    # "HTTP-Referer": "http://localhost",
    # "X-Title": "Local Test Script",
}

# =========================
# CHAT MEMORY (last 3 msgs)
# =========================
chat_history = []


def call_ai(messages):
    payload = {
        "messages": messages,
        "model": MODEL,  # Swap this to try other models
        "temperature": 0.7
    }

    r = requests.post(API_URL, headers=HEADERS, json=payload, timeout=120)

    if r.status_code != 200:
        print("\n❌ API Error:", r.status_code)
        print(r.text)
        return "Error contacting AI."

    data = r.json()

    try:
        return data["choices"][0]["message"]["content"]
    except:
        print("\n⚠️ Unexpected response format:")
        print(json.dumps(data, indent=2))
        return "Parsing error."


# =========================
# TERMINAL LOOP
# =========================
print(f"\n🧠 OpenRouter Terminal Chat ({MODEL})")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye 👋")
        break

    chat_history.append({"role": "user", "content": user_input})
    context = chat_history[-3:]
    response = call_ai(context)
    print("\nAI:", response, "\n")
    chat_history.append({"role": "assistant", "content": response})