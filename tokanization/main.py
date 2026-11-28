import tiktoken


enc=tiktoken.encoding_for_model("gpt-4o")

text="Hey their! My name is Rajeshwara Reddy"
tokens=enc.encode(text)

print(tokens)

decode=enc.decode(tokens)
print(decode)