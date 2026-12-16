# Building a ReAct Tool-Calling Agent with Groq

## 🚀 What I Learned Today
- How the ReAct (`Thought` → `Action` → `Observation` → `Final Answer`) loop lets an LLM call external Python functions step by step instead of answering in a single pass.
- How to register Python functions in a `tools` dictionary and parse `Action: tool_name(argument)` lines using regular expressions (`re.search`).
- How to append `assistant` actions and `user` `Observation:` messages back into `messages` so the model keeps track of tool outputs across steps.
- How using `stop=["Observation:"]` and a bounded `for step in range(5):` loop prevents the model from hallucinating tool outputs or looping endlessly.

## 💻 Code Example
- `react_agent.py`: Implements a shopping assistant agent using `openai/gpt-oss-120b` on Groq with `get_product_price` and `calculator` tools to check product prices and compute remaining balance.

## 🧠 Key Takeaways / Notes
- Formatting examples in the system prompt help enforce exact function call syntax and avoid keyword arguments or multiple tool calls in one step.
- Calling `eval(expression)` in `calculator` works for quick demos, but untrusted expressions in real apps need safer parsing or validation.
- Adding a short `sleep(5)` between steps helps space out API calls and avoid rate-limit spikes during multi-step runs.
