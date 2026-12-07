import os
import requests
import json

PROVIDERS = [
    {
        "name": "Groq",
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "key_env": "GROQ_API_KEY",
        "model": "llama-3.3-70b-versatile"
    },
    {
        "name": "Cerebras",
        "url": "https://api.cerebras.ai/v1/chat/completions",
        "key_env": "CEREBRAS_API_KEY",
        "model": "llama3.1-70b"
    },
    {
        "name": "Ollama Local",
        "url": "http://localhost:11434/v1/chat/completions",
        "key_env": None,
        "model": "qwen3.8-27b"
    }
]

def chat_with_fallback(prompt):
    for provider in PROVIDERS:
        print(f"Trying provider: {provider['name']}...")
        headers = {"Content-Type": "application/json"}
        if provider["key_env"]:
            key = os.environ.get(provider["key_env"])
            if not key:
                print(f"-> Skipped {provider['name']} (API key {provider['key_env']} not set).")
                continue
            headers["Authorization"] = f"Bearer {key}"
        
        payload = {
            "model": provider["model"],
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 100
        }
        
        try:
            resp = requests.post(provider["url"], json=payload, headers=headers, timeout=10)
            if resp.status_code == 200:
                print(f"Success with {provider['name']}!")
                return resp.json()
            else:
                print(f"-> Failed with status {resp.status_code}: {resp.text}")
        except Exception as e:
            print(f"-> Error connecting to {provider['name']}: {e}")
            
    print("All providers failed or require keys. Falling back to local offline mode.")
    return {"error": "All providers exhausted."}

if __name__ == "__main__":
    result = chat_with_report = chat_with_fallback("Hello, are you ready?")
    print(json.dumps(result, indent=2))
