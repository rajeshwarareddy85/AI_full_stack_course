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

#zero shot prompting is direct giving instruction to the system.
SYSTEM_PROMPT="""
you can ans only coding related question. do not any other than any question if any question other than that give sorry.

for examples:
Q: can you explain a + b whole square?
A: sorry i can help you only coding related question!.

Q: can you solve add a+b value?
A: def add(a,b):
      return a+b



"""

payload = {
  
  "messages": [
      {"role":"system","content":SYSTEM_PROMPT},
    {
      "role": "user",
      "content": "can you write code for adding a + b ."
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


#defination
#few_shot prompting: the model is provided with few example before asking it to generate a response