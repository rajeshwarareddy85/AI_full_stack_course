import os
from dotenv import load_dotenv
import requests
import json
load_dotenv()

invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"
stream = True

headers = {
    "Authorization": f"Bearer {os.environ['NVIDIA_API_KEY']}", 
    "Accept": "text/event-stream" if stream else "application/json",
}

payload = {
  
  "messages": [
      {"role":"system", "content":"you are a expert in Math only give answer with math related question if other than give sorry i work only math related question."},
    {
      "role": "user",
      "content": "can you slove a + b whole square."
    }
  ],
  "model": "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning",
  "max_tokens": 65536,
  "reasoning_budget": 16384,
  "stream": stream,
  "temperature": 0.6,
  "top_p": 0.95
}

response = requests.post(invoke_url, headers=headers, json=payload, stream=stream)

if stream:
    for line in response.iter_lines():
        if not line:
            continue
        line = line.decode("utf-8")
        if not line.startswith("data: "):
            continue
        data = line[6:]
        if data == "[DONE]":
            break
        delta = json.loads(data)["choices"][0]["delta"]
        content = delta.get("content")
        if content:
            print(content, end="", flush=True)
    print()
else:
    print(response.text)  # check the raw text first
    message = response.json()["choices"][0]["message"]
    print(message["content"])