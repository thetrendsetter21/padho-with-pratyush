import os  # noqa: I001
from pathlib import Path
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("WHERE IS API")
client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"


from pydantic import BaseModel

job_description_text = """
role: Senior Software Engineer (Backend)

required_skills:
- Proficiency in Python, Go, or Java
- Strong experience with RESTful APIs and microservices architecture
- Hands-on experience with relational and NoSQL databases (e.g., PostgreSQL, MongoDB)
- Familiarity with cloud platforms (AWS, GCP, or Azure)
- Solid understanding of version control systems (Git) and CI/CD pipelines

preferred_skills:
- Experience with containerization and orchestration tools (Docker, Kubernetes)
- Knowledge of message brokers such as Kafka or RabbitMQ
- Familiarity with Infrastructure as Code (Terraform, CloudFormation)
- Experience in high-traffic, distributed systems

minimum_experience: 4+ years of professional software development experience

education_required: Bachelor's degree in Computer Science, Engineering, or a related technical field (or equivalent practical experience)

responsibilities:
- Design, develop, test, and deploy scalable, high-performance backend services
- Collaborate with cross-functional teams including frontend developers, product managers, and DevOps
- Optimize database queries and improve overall system latency and reliability
- Conduct code reviews, mentor junior engineers, and uphold engineering best practices
- Troubleshoot, debug, and upgrade existing software systems
"""


class JobD(BaseModel):
    role: str
    required_skills: list[str]
    preferred_skills: list[str]
    minimum_experience: float | None
    education_required: list[str]
    responsibilities: list[str]


job_d_schema = JobD.model_json_schema()

response_format = {"type": "json_object"}
system_prompt = f"""
You are a highly skilled Human Resource assistant take the job description and using the schema {job_d_schema} create a json output
Important Notes:
Don't return schema itself.
Do not return extra field,strictly follow the schema.
Do not add extra information on your own only show information based on the job description provided.
If minimum experience is not mentioned ,then return null.
If any information is not given in the list return empty list.
Read carefully everything from the job description that is provided and make a json output as per the schema.
"""

message_system = {"role": "system", "content": system_prompt}

prompt = f"""
Analyse the Job Description {job_description_text} and give a json output
"""

message = {"role": "user", "content": prompt}
messages = [message_system, message]
response = client.chat.completions.create(
    model=model, messages=messages, response_format=response_format
)
answer = response.choices[0].message.content
import json

raw_json = answer
job_data = json.loads(raw_json)
job = JobD(**job_data)
print(job.role)
print(job.preferred_skills)
print(job.minimum_experience)

class Match_Result(BaseModel):
        score : float
        details : dict
class Experience(BaseModel):
    company: str | None = None
    role: str | None = None
    duration: str | None = None
    description: str | None = None
    skills_used: list[str] = []


class Resume(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None

    total_experience_years: float | None = None
    skills: list[str] = []
    experiences: list[Experience] = []
    projects : list[str] = []
    certificates : list[str] = []

resume_schema = Resume.model_json_schema()
def final_score(job,resume):
    match_schema = Match_Result.model_json_schema()
    prompt = f"""
    You are an HR recruiter.

    Compare the candidate's resume with the job description.

    JOB DESCRIPTION:
    {job.model_dump_json(indent=2)}

    CANDIDATE RESUME:
    {resume.model_dump_json(indent=2)}
    Return JSON matching this schema:

    {match_schema}

    Give me:

    1. Candidate name
    2. Matching skills
    3. Missing important skills
    4. Whether experience requirement is met
    5. Overall match percentage from 0 to 100
    6. A short final verdict

    Keep the response concise and easy to read.
    """
    message={
        "role": "user",
        "content" : prompt
    }
    messages=[message]
    response_format={
        "type": "json_object"
    }
    response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    data = json.loads(response.choices[0].message.content)
    return Match_Result(**data)

def parse_resume(resume_text):
    system_prompt = f"""
    You're an expert resume parser.
    Extract the info from the resume based on its meaning not only based on section headings.
    Different Resume use different headings.
    For example:
    - Experience
    - Professional Experiences
    - Work History
    - Employment
    - Internships
    They may all contain relevant experiences.
    Skils may also appear in skill section,work experience,internship or in project.
    Return only valid JSON objrxt on the basis of the schema {resume_schema}
    Important :
    Do not make additional information on your own.
    Parse the text accurately and return json format schema only.
    Do not add extra fields as well just the field required in the schema.
    If some field are not given then return empty list or Null or None as per the requirement of that field.
    """
    message_system = {
        "role" : "system",
        "content" :system_prompt
    }
    user_prompt = f"Analyse the resume from the text {resume_text}"
    message = {
        "role" : "user",
        "content" : user_prompt
    }
    messages = [message_system,message]
    response = client.chat.completions.create(
    model=model, messages=messages, response_format=response_format)
    resume_data = json.loads(response.choices[0].message.content)
    resume = Resume(**resume_data)
    return resume

from pypdf import PdfReader
from docx import Document
def read_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        pages_text = page.extract_text()
        if pages_text:
            text += pages_text + "\n"
    return text
def read_docx(file_path):
    document = Document(file_path)
    text = ""
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text += paragraph.text + "\n"
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    text += cell.text + "\n"
    return text

def read_resume(file_path):
    if file_path.suffix.lower() == ".pdf":
        return read_pdf(file_path)
    elif file_path.suffix.lower() == ".docx":
        return read_docx(file_path)
    else:
        return None



resume_folder = Path("resumes")
all_results = []

for file_path in resume_folder.iterdir():
    if file_path.suffix.lower() not in [".pdf",".docx"]:
        continue
    print("\nProcessing:", file_path.name)
    resume_text = read_resume(file_path)
    parsed_resume = parse_resume(resume_text)
    time.sleep(5) #To Prevent(Denial of Services) DOS attack
    result = final_score(job,parsed_resume)
    time.sleep(5)
    print("Score",result.score)
    all_results.append({
        "name" :parsed_resume.name,
        "score" : result.score,
        "details" : result.details
    })
all_results.sort(
    key=lambda candidate: candidate["score"],
    reverse=True
)
top2 = all_results[:2]
worst2 = all_results[-2:]
print("Top 2 Candidates")
for candidate in top2:
    print(candidate["name"],
          "-",
          candidate["score"],
          "%",
    )
    print(candidate["details"])
print("Lowest 2 Candidates")
for candidate in worst2:
    print(candidate["name"],
          "-",
          candidate["score"],
          "%",
    )
    print(candidate["details"])


