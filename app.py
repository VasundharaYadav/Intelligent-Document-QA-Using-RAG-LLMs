import requests

url = "http://localhost:11434/api/generate"

payload = {
    "model": "llama3.2:1b",
    "prompt": "Explain Artificial Intelligence.",
    "stream": False
}

response = requests.post(url, json=payload)

response.raise_for_status()

result = response.json()

print(result["response"])