# Resume Parser & Candidate Matcher (`week1/day5`)

An AI-powered resume screening pipeline built as part of the **Padho with Pratyush** AI Engineering series. It reads `.pdf` and `.docx` resumes, parses unstructured candidate details into validated **Pydantic** models using the **Groq API**, and scores each candidate against a target job description.

## Features

- **Structured Job Description Parsing:** Extracts role title, required/preferred skills, minimum experience, education, and responsibilities into a typed `JobD` schema.
- **Multi-Format Resume Extraction:** Reads `.pdf` files (`pypdf`) and `.docx` files (`python-docx`, including text inside tables).
- **Semantic Resume Parsing:** Extracts candidate contact details, total years of experience, skills, work/internship history, projects, and certifications into a structured `Resume` schema regardless of custom section headings.
- **Automated Candidate Scoring & Ranking:** Compares every parsed resume against the job description, calculates a match score (`0–100%`), explains matched and missing skills, and prints the top 2 and lowest 2 candidates.

## Directory Structure

```text
padho-with-pratyush/
├── .env                          # Environment variables (GROQ_API_KEY)
├── .gitignore                    # Git ignore rules
└── week1/
    └── day5/
        ├── .python-version       # Pinned Python version
        ├── .venv/                # Local uv virtual environment
        ├── pyproject.toml        # Project metadata & dependencies
        ├── uv.lock               # Locked dependency tree
        ├── README.md             # Project documentation
        ├── resume_parser.py      # Main parsing & candidate scoring script
        ├── resumes/              # Input resumes (.pdf and .docx)
        │   ├── Aarav Shar...pdf
        │   ├── Ananya Des...docx
        │   ├── Meera Nair...pdf
        │   └── Rohan Verm...docx
        └── src/                  # Additional source modules
```

## Setup & Installation

1. **Navigate to the Day 5 folder:**
   ```bash
   cd week1/day5
   ```

2. **Sync dependencies with `uv`:**
   ```bash
   uv sync
   ```
   *(If you haven't created the environment yet, run `uv venv && uv sync`.)*

3. **Configure your Groq API key:**
   Ensure a `.env` file exists in the repository root (`padho-with-pratyush/.env`) or inside `week1/day5/` with:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Usage

Place `.pdf` or `.docx` resumes inside `week1/day5/resumes/` and run:

```bash
uv run resume_parser.py
```

*(Or activate `.venv` first with `source .venv/bin/activate` and run `python resume_parser.py`.)*

### Example Output

```text
Processing: Meera Nair.pdf
Score 0.0

Top 2 Candidates
...
Lowest 2 Candidates
Meera Nair - 0.0 %
{'candidate_name': 'Meera Nair', 'matching_skills': [], 'missing_important_skills': [...], 'experience_met': False, 'overall_match_percentage': 0, 'final_verdict': 'Candidate does not meet the technical requirements for the Senior Software Engineer (Backend) role.'}
```

## Tech Stack

- **Python 3.15+**
- **Groq Python SDK** (`openai/gpt-oss-20b` with JSON object mode)
- **Pydantic** (schema enforcement & validation)
- **pypdf** & **python-docx** (document text extraction)
- **python-dotenv** (environment variable management)
- **uv** (dependency & virtual environment management)
