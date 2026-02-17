import requests
import json
import os

from dotenv import load_dotenv

# LOAD ENV FILE
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
env_path = os.path.join(parent_dir, ".env")
load_dotenv(dotenv_path=env_path)

# =========================
# CONFIG
# =========================
ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID").strip()
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN").strip()
MODEL      = "@cf/meta/llama-3.1-8b-instruct-fast"

API_URL = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/{MODEL}"

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json",
}

# =========================
# CHAT MEMORY (last 3 msgs)
# =========================
chat_history = []


def call_ai(messages):
    payload = {"messages": messages}

    r = requests.post(API_URL, headers=HEADERS, json=payload, timeout=120)

    if r.status_code != 200:
        print("\n❌ API Error:", r.status_code)
        print(r.text)
        return "Error contacting AI."

    data = r.json()

    # Cloudflare response extraction
    try:
        return data["result"]["response"]
    except:
        print("\n⚠️ Unexpected response format:")
        print(json.dumps(data, indent=2))
        return "Parsing error."


# =========================
# TERMINAL LOOP
# =========================
print("\n🧠 Cloudflare Workers AI Terminal Chat")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye 👋")
        break

    # Add user message
    chat_history.append({"role": "user", "content": user_input})

    # Keep only last 3 messages
    context = chat_history[-3:]

    # Call AI
    response = call_ai(context)

    # Print reply
    print("\nAI:", response, "\n")

    # Add AI reply to history
    chat_history.append({"role": "assistant", "content": response})
