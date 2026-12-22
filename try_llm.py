from studybuddy.llm import get_llm

roles = {
    "Patient teacher": "You are a patient teacher for absolute beginners.",
    "Strict examiner": "You are a strict examiner.",
    "Cricket friend": "You are a friend who explains everything with cricket examples.",
}
question = "Explain what an LLM is in 3 short lines."

for name, role in roles.items():
    reply = get_llm().invoke([("system", role), ("human", question)])
    print(f"\n=== {name} ===\n{reply.content}")

for temp in [0, 1]:
    reply = get_llm(temp).invoke([("system", roles["Cricket friend"]), ("human", question)])
    print(f"\n=== Temperature {temp} ===\n{reply.content}")