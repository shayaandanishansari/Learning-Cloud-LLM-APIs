import requests
import os
from dotenv import load_dotenv

# LOAD ENV FILE
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
env_path = os.path.join(parent_dir, ".env")
load_dotenv(dotenv_path=env_path)

ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID").strip()
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN").strip()
MODEL = "@cf/meta/llama-3-8b-instruct"

url = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/{MODEL}"

payload = {
    "messages": [{"role": "user", "content": "Reply with just: OK"}]
}

r = requests.post(url, headers={"Authorization": f"Bearer {API_TOKEN}"}, json=payload)

print("STATUS:", r.status_code)
print("BODY:", r.text[:1200])
