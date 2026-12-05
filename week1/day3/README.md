# Day 3: Understanding Tokens and Cost Control

## 🚀 What I Learned Today
- Learned what a **token** actually is (sub-word building blocks rather than full words).
- Differentiated between **input tokens** (prompts) and **completion tokens** (responses).
- Explored production parameters like `max_tokens` to set an emergency brake against runaway costs.
- Checked the `finish_reason` field to see if a response finished naturally (`stop`) or was cut short due to token limits (`length`).

## 💻 Code Example
- `tokens.py`: Implemented a multi-prompt loop, tracked token consumption via `response.usage`, and limited output size using `max_tokens`.

## 🧠 Key Takeaways / Notes
- LLMs charge based on total token count, making token optimization a crucial skill for building cost-effective production applications.
