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
prompt1="hii"
prompt2="explain the time travel in simple words "
prompt3="write a eassy on the machine learning in the 200 words"
##content="Do you know the meaning of the i love you"
prompts=[prompt1, prompt2, prompt3]
for prompt in prompts:
  message = {"role": role, "content": prompt}
  messages = [message]
  response = client.chat.completions.create(model=model, messages=messages, max_tokens=5000)
  usage = response.usage
  print(f"Prompt: {prompt}-------------> response tokens: {usage.prompt_tokens}, completion tokens: {usage.completion_tokens}, total tokens: {usage.total_tokens}. finish reason: {response.choices[0].finish_reason}")