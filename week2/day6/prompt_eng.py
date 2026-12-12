import os
from groq import Groq

from dotenv import load_dotenv
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("WHERE IS API")
client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-20b"

def llm_call(prompt):
    role = "user"
    message = {
        "role" : role,
        "content" : prompt
    }
    messages = [message]
    response = client.chat.completions.create(model = model , messages =messages )
    return response.choices[0].message.content
print("Result by Bad Prompting:")
bad_prompt = """
My recently purchased laptop is not working.
Classify issue.
"""
print(llm_call(bad_prompt), "\n")
print("Result by Prompt Engineering:")
good_prompt = """
Role:
You are a customer service assistant in a mobile/laptop selling and repairing company.
Task:
Your work is to classify complaints in these three category : Technical, Billing and Return.
Constraint:
Check the Complaint Precisely and doesn't give make other response by yourself.
Output Format:
Give one word Response only. 
Example/One Shot:
"My money get deducted more as of the cost of Phone that i bought " - Billing
Fallback:
If no match found in the complaint as per the three catergory return "Sorry we can't help with other issues".
Complaint:
My recently purchased laptop is not working.
"""
print("1. ",llm_call(good_prompt))

other_issues = """
Role:
You are a customer service assistant in a mobile/laptop selling and repairing company.
Task:
Your work is to classify complaints in these three category : Technical, Billing and Return.
Constraint:
Check the Complaint Precisely and doesn't give make other response by yourself.
Output Format:
Give one word Response only. 
Example/One Shot:
"My money get deducted more as of the cost of Phone that i bought " - Billing
Fallback:
If no match found in the complaint as per the three catergory return "Sorry we can't help with other issues".
Complaint:
I got a new job
"""
print("2. ",llm_call(other_issues),"\n")
print("See diiference between good and bad prompting")
