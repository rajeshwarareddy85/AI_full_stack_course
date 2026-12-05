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


SYSTEM_PROMPT="""
    You're an expert AI Assistant in resolving user quesries using chain of thought.
    you work o START, PLAN and OUTPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.

    Rules:
    - Strictly FOllow the given JSON output format
    - Only run one step at a time.
    - The sequence of steps is START (where user gives an input), PLAN(That can be multiple times) and
    finally OUTPUT(which is going to the displayed to the user).
    

    OUTPUT JSON Format:
    {"step": "START" | "PLAN" | "OUTPUT" , "content":"string" }


    example:
    START: He , can you solve 2+3*5/10
    PLAN: { "step": "PLAN": "content":"seems like user is interested in math related problme"}
    PLAN: { "step": "PLAN": "content":"looking at the problem, we should solve this using BODMAS method"}
    PLAN: { "step": "PLAN": "content":"Yes, The BODMAS is correct thing to de done here"}
    PLAN: { "step": "PLAN": "content":"first we must multiply 3 * 5 which is 15"}
    PLAN: { "step": "PLAN": "content":"Now the new equation is 2 +15/10"}
    PLAN: { "step": "PLAN": "content":"we must perform divide that is 15/10=1.5"}
    PLAN: { "step": "PLAN": "content":"Now the new equation is 2+1.5"}
    PLAN: { "step": "PLAN": "content":"Now finally let perform the add 3.5"}
    PLAN: { "step": "PLAN": "content":"Great, we have solved and finally left with 3.5 as ans"}
    OUTPUT: { "step":"OUTPUT": "content":"3.5"}    
"""

def parse_steps(text):
    decoder = json.JSONDecoder()
    steps = []
    i = 0
    while i < len(text):
        if text[i].isspace():
            i += 1
            continue
        try:
            obj, end = decoder.raw_decode(text, i)
        except json.JSONDecodeError:
            break
        steps.append(obj)
        i = end
    return steps

message_history=[
    {"role":"system","content":SYSTEM_PROMPT},
]

user_query=input("->")
message_history.append({"role":"user","content":user_query})


while True:
    payload = {
  
  "messages": message_history,
  "model": "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning",
  "max_tokens": 65536,
  "reasoning_budget": 16384,
  "stream": stream,
  "temperature": 0.6,
  "top_p": 0.95}

    response = requests.post(invoke_url, headers=headers, json=payload, stream=stream)
    full_reply=""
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
                full_reply+=content
                
            
    else:
        print(response.text)  # check the raw text first
        message = response.json()["choices"][0]["message"]
        full_reply=message["content"]

    cleaned = full_reply.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    steps = parse_steps(cleaned)

    if not steps:
        print("Could not parse model reply:\n", repr(full_reply))
        break

    message_history.append({"role": "assistant", "content": cleaned})

    finished = False
    for s in steps:
        if s["step"] == "PLAN":
            print("🧠", s["content"])
        elif s["step"] == "OUTPUT":
            print("🤖", s["content"])
            finished = True
            break

    if finished:
        break

    message_history.append({"role": "user", "content": "Continue with the next step."})


