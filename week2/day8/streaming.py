import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("WHERE IS API")
client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"
role = "user"
prompt = "What is Internet and why it is useful in today's world"
# Messege need role and content
message = {"role": role, "content": prompt}
messages = [message]
stream = client.chat.completions.create(model=model, messages=messages,stream = True)

for chunk in stream:
    content = chunk.choices[0].delta.content
    if content:
        print(content,end = "",flush=True)#Flush = True means as the content get generated it will display on the Terminal