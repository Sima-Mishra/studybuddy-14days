# Day 1: What is an AI agent?

## AI agent
An AI agent is an AI that uses tools and takes steps to complete a goal. A chatbot mostly just replies, but an agent can act.

## The four circles
- AI: machines doing smart tasks (chess computer, GPS route planner)
- ML: AI that learns from data (spam filter, house price prediction)
- DL: ML using many-layered neural networks (face unlock, speech recognition)
- GenAI: DL that creates new content (ChatGPT, AI image generators)

<img width="494" height="614" alt="image" src="https://github.com/user-attachments/assets/11792ae2-ffc5-4a17-8118-a566c8d42a9e" />

## How LLMs work
- An LLM predicts the next token (a word or part of a word), one at a time.
- Training: pre-training on lots of text, then instruction tuning, then human feedback (RLHF).
- Context window: how many tokens the model can handle at once.
- Weakness: it can sound confident and still be wrong (hallucination).

## Short history
GPT-2 (2019), GPT-3 (2020), ChatGPT (2022), then many models.
- Open-weight: Llama, Gemma, Mistral
- Closed: GPT, Gemini, Claude

## Chatbot test
- Same question twice:
  First chat - <img width="946" height="424" alt="image" src="https://github.com/user-attachments/assets/ea47a2c6-e6bc-4221-9b95-8e444ae1ec33" />
  Second chat but same question - <img width="996" height="509" alt="image" src="https://github.com/user-attachments/assets/856be945-737a-492d-87ec-d58b1de06415" />

  Result - Same question twice: Both answers suggested learning daily and building projects, but the methods differed. One used Learn → Practice → Create, and the other used Learn → Experiment → Build → Explain. One also stressed understanding why AI works, while the other focused on using it for real problems.
  
- Hallucination test:
  - I asked [question - Tell me three facts about the history of my school KV Sunjuwan jammu].
  - It said [answer - <img width="975" height="389" alt="image" src="https://github.com/user-attachments/assets/4d6a33c6-450f-4af1-aefe-1c3757c9a46c" />],
  - but the truth is correct fact - <img width="1686" height="349" alt="image" src="https://github.com/user-attachments/assets/2e5a4fad-cf6e-4365-b26f-6ba4d6b4e22e" />
  - **Result:** The facts matched the source I checked, so I found no hallucination.
