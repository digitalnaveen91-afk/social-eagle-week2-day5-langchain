from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

prompt = """Give exactly 5 healthy vegetarian South Indian breakfast ideas.
Avoid peanuts, groundnuts, peanut oil and peanut-derived ingredients.
Avoid cross-contamination and bitter gourd.
Return exactly 5 numbered ideas, one per line. No introduction."""

reply = llm.invoke(prompt)
print(reply.content)
