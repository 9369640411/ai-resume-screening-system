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
content="Do you know the meaning of the i love you" 
message = {"role": role, "content": content}
messages = [message]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)