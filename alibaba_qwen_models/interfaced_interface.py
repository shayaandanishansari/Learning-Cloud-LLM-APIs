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
API_TOKEN = os.getenv("QWEN_API_KEY")
API_URL = "https://dashscope-intl.aliyuncs.com/compatible-mode/v1/chat/completions"


HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json",
}

# =========================
# CHAT MEMORY (last 3 msgs)
# =========================
chat_history = []


def call_ai(messages):
    # Qwen requires the 'model' field
    payload = {
        "messages": messages,
        "model": "qwen-turbo"  # Try 'qwen-plus' or 'qwen-max'
    }

    r = requests.post(API_URL, headers=HEADERS, json=payload, timeout=120)

    if r.status_code != 200:
        print("\n❌ API Error:", r.status_code)
        print(r.text)
        return "Error contacting AI."

    data = r.json()

    # OpenAI-Compatible response extraction
    try:
        return data["choices"][0]["message"]["content"]
    except:
        print("\n⚠️ Unexpected response format:")
        print(json.dumps(data, indent=2))
        return "Parsing error."


# =========================
# TERMINAL LOOP
# =========================
print("\n🧠 Qwen Terminal Chat")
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