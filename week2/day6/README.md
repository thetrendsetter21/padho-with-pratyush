# Prompt Engineering & Structured Specifications (`week2/day6`)

An experimental prompt design workspace built as part of the **Padho with Pratyush** AI Engineering series. It tests structured prompt specifications—covering **Role**, **Task**, **Constraints**, **Output Format**, **Example (One-Shot)**, and **Fallback**—and compares model outputs against unstructured prompting.

## Features

- **Structured Prompt Specifications:** Organizes prompts around clear sections so the model follows consistent instructions instead of guessing.
- **One-Shot Guidance:** Uses an explicit example input-output pair (mapping a phone overcharge complaint to `Billing`) to demonstrate expected behavior.
- **Fallback Handling:** Defines a safe default response (such as `"Sorry we can't help"` for `"I got a new job"`) when inputs fall outside target categories.
- **Good vs. Bad Prompt Comparison:** Runs side-by-side prompt experiments via `llm_call(...)` and logs responses to `output.txt` for inspection.

## Directory Structure

```text
padho-with-pratyush/
├── .env                          # Environment variables (GROQ_API_KEY)
├── .gitignore                    # Git ignore rules
└── week2/
    └── day6/
        ├── .python-version       # Pinned Python version
        ├── .venv/                # Local uv virtual environment
        ├── pyproject.toml        # Project metadata & dependencies
        ├── uv.lock               # Locked dependency tree
        ├── README.md             # Project documentation
        ├── output.txt            # Logged outputs from prompt experiments
        ├── prompt_eng.py         # Main prompt engineering & comparison script
        └── src/                  # Additional source modules
```

## Setup & Installation

1. **Navigate to the Day 6 folder:**
   ```bash
   cd week2/day6
   ```

2. **Sync dependencies with `uv`:**
   ```bash
   uv sync
   ```
   *(If you haven't created the environment yet, run `uv venv && uv sync`.)*

3. **Configure your Groq API key:**
   Ensure a `.env` file exists in the repository root (`padho-with-pratyush/.env`) or inside `week2/day6/` with:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Usage

Run the prompt engineering script to execute the test cases and write results to `output.txt`:

```bash
uv run prompt_eng.py
```

*(Or activate `.venv` first with `source .venv/bin/activate` and run `python prompt_eng.py`.)*

### Example Output

```text
2.  <output from llm_call(other_issues)>

See diiference between good and bad prompting
```

## Tech Stack

- **Python 3.15+**
- **Groq Python SDK** (`llm_call(...)` integration)
- **python-dotenv** (environment variable management)
- **uv** (dependency & virtual environment management)
