import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
import studybuddy.llm  # loads .env

models = {
    "Groq large (gpt-oss-120b)": ChatGroq(model="openai/gpt-oss-120b"),
    "Groq small (gpt-oss-20b)": ChatGroq(model="openai/gpt-oss-20b"),
    "Local (llama3.2:1b)": ChatOllama(model="llama3.2:1b"),
}
questions = [
    "What is generative AI? Answer in one line.",
    "Explain tokens to a beginner in 2 lines.",
    "A shop sells 3 pens for 20 rupees. What do 12 pens cost?",
]

for q in questions:
    print(f"\n##### {q}")
    for name, model in models.items():
        start = time.time()
        answer = model.invoke(q).content
        print(f"\n{name}: {time.time() - start:.1f}s\n{answer}")