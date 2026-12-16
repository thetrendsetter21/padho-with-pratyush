# Streaming Responses from an LLM with Groq

## 🚀 What I Learned Today
- How streaming works with LLM chat completions (`stream=True`) so tokens arrive incrementally instead of waiting for the full response.
- How to read incremental text chunks from `chunk.choices[0].delta.content` in the Groq Python SDK.
- How `print(content, end="", flush=True)` prints tokens immediately to the terminal without line breaks or output buffering delay.
- How to load `GROQ_API_KEY` safely using `python-dotenv` and fail early with a clear error if the key is missing.

## 💻 Code Example
- `streaming_llm.py`: Sends a prompt to the `openai/gpt-oss-20b` model via the Groq client with streaming enabled and prints each chunk as it arrives.

## 🧠 Key Takeaways / Notes
- Streaming improves perceived responsiveness for longer prompts and explanations because output starts appearing right away.
- Always check `if content:` before printing, since early or final stream chunks can have empty or `None` delta content.
- Keep `.env` ignored in Git (via `.gitignore`) so `GROQ_API_KEY` is never committed to your repository.
