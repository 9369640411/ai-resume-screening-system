import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")
client = Groq(api_key=api_key)
model="openai/gpt-oss-120b"
role="user"
content="suggest a any  name for the my new product related to the clothing company"
message_system = {"role": "system", "content": "You are my brand ambassador and suggest for the name for my new product "}
message = {"role": role, "content": content}
messages = [message_system, message]
response = client.chat.completions.create(model=model, messages=messages, temperature=0)
print(response.choices[0].message.content)