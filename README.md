# Learning LLMs - API Testing Playground

A hands-on testing repository for exploring different LLM providers and their APIs. Comparing performance, pricing, and ease of integration across multiple cloud AI platforms. Built for early-stage development and cost-efficient experimentation.

## Providers Tested

- **Alibaba Qwen** (alibaba_qwen_models/) - DashScope API (qwen-turbo, qwen-plus, qwen-max)
- **Cloudflare Workers AI** (cloudflare_models/) - Edge-based inference (Llama, Mistral, etc.)
- **Google Gemini** (gemini_models/) - Gemini API via AI Studio
- **xAI Grok** (grok_models/) - Grok models API
- **OpenRouter** (openrouter_models/) - Unified API for 50+ models (free and paid)

## Quick Start

1. Install dependencies:
```
pip install -r requirements.txt
```

2. Set up API keys:
Create a .env file in the root directory:
```
DASHSCOPE_API_KEY=sk-...
OPENROUTER_API_KEY=sk-or-...
```

3. Run tests:
```
python alibaba_qwen_models/test.py
python openrouter_models/test.py
```

## Structure

Each provider folder contains:
- test.py - Simple requests-based API test script
- usage.png - Screenshot of API usage/rate limits
- interfaced_testing.py - More advanced chat interface (where applicable)

## Findings

Check findings.md for:
- Cost comparisons
- Rate limit analysis
- Response quality notes
- Best use cases for each provider

## Key Learnings

- Free tiers: OpenRouter and Cloudflare offer generous free tiers
- Speed: Direct endpoints (Qwen) are faster than routers (OpenRouter)
- Flexibility: OpenRouter allows model switching without code changes
- Budget: Around 1-2 USD per month is sufficient for 200 messages per day with Qwen

## Tech Stack

- Language: Python 3.8+
- HTTP Client: requests (no heavy SDKs)
- Env Management: python-dotenv
- Purpose: Learning and Comparison

Built for learning and comparison purposes. All scripts use simple requests library for minimal dependencies.
