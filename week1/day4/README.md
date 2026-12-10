# Structured Customer Ticket Extraction (`week1/day4`)

A Python script built while learning AI engineering from the **Padho with Pratyush** series. It uses the **Groq API** (`openai/gpt-oss-20b`) with JSON object mode and **Pydantic** to extract structured fields (`name`, `email`, `issue`) from an unstructured customer support ticket.

## Features

- **Schema-Guided Extraction:** Uses `Ticket.model_json_schema()` to instruct the model on the exact JSON structure required.
- **Structured Output & Validation:** Parses the raw JSON response and validates it into a typed `Ticket` Pydantic model.
- **Field Access:** Prints both the raw JSON output and individual parsed attributes (`ticket.name`, `ticket.email`, `ticket.issue`).

## Directory Structure

```text
padho-with-pratyush/
├── .env                          # Environment variables (GROQ_API_KEY)
├── .gitignore                    # Git ignore rules
└── week1/
    └── day4/
        ├── .python-version       # Pinned Python version
        ├── .venv/                # Local uv virtual environment
        ├── json_pydantic.py      # Ticket extraction & Pydantic validation script
        ├── pyproject.toml        # Project dependencies & configuration
        ├── README.md             # Project documentation
        ├── src/                  # Additional source files
        └── uv.lock               # Locked dependency versions
```

## Setup & Installation

1. **Navigate to the Day 4 directory:**
   ```bash
   cd week1/day4
   ```

2. **Install dependencies with `uv`:**
   ```bash
   uv sync
   ```

3. **Set your Groq API key:**
   Add `GROQ_API_KEY` to `.env` in the repository root (`padho-with-pratyush/.env`) or inside `week1/day4/.env`:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Usage

Run the script with `uv`:

```bash
uv run json_pydantic.py
```

*(Or activate `.venv` and run `python json_pydantic.py`.)*

## Tech Stack

- **Python**
- **Groq Python SDK** (`openai/gpt-oss-20b`)
- **Pydantic**
- **python-dotenv**
- **uv**
