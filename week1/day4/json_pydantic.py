import os  # noqa: I001
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("WHERE IS API")
client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"

#Sturctured output
from pydantic import BaseModel


class Ticket(BaseModel):
    name :str
    email :str
    issue :str
schema = Ticket.model_json_schema()
response_format ={
    "type": "json_object" 
}
system_prompt = f"""
Extract the personal information from the ticket based on the schema 
{schema} and give me a json output.
"""
message_system = {
    "role":"system",
    "content": system_prompt
}

role = "user"
text  = "Hey there i am xyz .My address is Prayagraj .I purchased a new phoe from your shop a month and it battery is draining very quickly i need a battery replacement .Please let me know when do i visit for the replacement by contacting me at email xyz@gmail.com"
prompt = f"""
This is a customer ticket. Please extract the personal information from this
{text}
"""
# Messege need role and content
message = {"role": role, "content": prompt}
messages = [message_system,message]
response = client.chat.completions.create(model=model, messages=messages,response_format = response_format)
answer = response.choices[0].message.content
print(answer)

# How to read 
import json
raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)
print(ticket.name)
print(ticket.email)
print(ticket.issue)
