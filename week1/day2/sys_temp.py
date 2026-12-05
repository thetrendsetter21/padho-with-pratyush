import os  # noqa: I001
# from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("WHERE IS API")
client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"

role = "user"
# prompt = "I love you"
# System
# message_system = {
#     "role" : "system",
#     "content" : "You're my strict office collegue and you're my manager"
# }
prompt = "Suggest me a name for my coffee company"
message_system = {
    "role" : "system",
    "content" : "You're a brand manager who suggest the brand name,name should be in single word .Suggest only one name"
}
# Messege need role and content
message = {"role": role, "content": prompt}
messages = [message_system,message]
#Temperature by default is 0 means Safe answer(between 0 to 2 for groq)
response = client.chat.completions.create(model=model, messages=messages,temperature = 1.6)
# print(response)
print("      ")
answer = response.choices[0].message.content
print(answer)
