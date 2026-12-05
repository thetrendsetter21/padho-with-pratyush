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

role = "user"
prompt1 = "Hi!"
prompt2 = "Explain time travel in detail"
prompt3 = "Write an essay on Machine Learning in 100 words"
prompts = [prompt1, prompt2, prompt3]
for prompt in prompts:
    message = {"role": role, "content": prompt}
    messages = [message]
    response = client.chat.completions.create(
        model=model, messages=messages, max_tokens=500
    )
    usage = response.usage
    print(
        f"{prompt} tokens = {usage.prompt_tokens} Completion Tokens = {usage.completion_tokens} Total tokens = {usage.prompt_tokens + usage.completion_tokens} Finish reason {response.choices[0].finish_reason}"
    )
# prompt = "Do you Spiderman"
# Messege need role and content
# message = {"role": role, "content": prompt}
# messages = [message]
# response = client.chat.completions.create(model=model, messages=messages)
