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
## for the structured data 

from pydantic import BaseModel
class Ticket(BaseModel):
    name: str
    product: str
    issue: str
    email_address: str
schema = Ticket.model_json_schema()
response_format = {
    "type": "json_object"
}
system_prompt = f"""
extarct the personal information from the ticket strictly based on the schema.give me a json fromatted output with the following schema:
{schema}
"""
message_system = {"role": "system", "content": system_prompt}

text="my name is pawan and i purcjased a new iphone 18 pro max which stoped working after 2 days .my address is delhi and my contact number is 8394375389 and email address is abc@gmail.com"
prompt=f"""
please extract the following information from the text:
{text}
"""
message = {"role": role, "content": prompt}
messages = [message_system, message]
response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
answer = response.choices[0].message.content
print(answer)



## how to read the json output and convert it into pydantic model
import json
raw_json = answer
data_file=json.loads(raw_json)
ticket = Ticket(**data_file)

print(ticket.name)
print(ticket.email_address)
print(ticket.issue)