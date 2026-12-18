from langchain_openai import ChatOpenAI

# The API key is read from the OPENAI_API_KEY environment variable
llm = ChatOpenAI(model="gpt-4o-mini")

prompt = """Give me exactly 5 healthy breakfast ideas.
Healthy means: high in protein or fibre, low in added sugar, and not deep fried.

Format:
- Numbered 1 to 5
- One line each
- No introduction and no closing text"""

reply = llm.invoke(prompt)

# reply is a whole message object. The text we want is in reply.content
# print(reply)  # uncomment to see the full object
print(reply.content)
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

prompt = (
    "Give exactly 5 healthy vegetarian South Indian breakfast ideas. "
    "Make them balanced and practical for Chennai. "
    "Strictly avoid peanuts, groundnuts, peanut oil, and all peanut-derived ingredients. "
    "Avoid cross-contamination. Do not include bitter gourd. "
    "Format: numbered, one line each, no preamble."
)

reply = llm.invoke(prompt)

# First run: inspect the complete message object
print(reply.content)