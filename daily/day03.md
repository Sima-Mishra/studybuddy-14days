# Day 3: Comparing models

| Model | Q1: Gen AI | Q2: Tokens | Q3: Pens | Avg time | Avg score |
| --- | --- | --- | --- | --- | --- |
| Groq gpt-oss-120b | 0.7s, 5/5 | 0.5s, 5/5 | 0.4s, 5/5 | 0.5s | 5.0 |
| Groq gpt-oss-20b | 0.6s, 5/5 | 0.6s, 5/5 | 0.6s, 4/5 | 0.6s | 4.7 |
| Ollama llama3.2:1b | 3.4s, 4/5 | 2.8s, 1/5 | 4.9s, 4/5 | 3.7s | 3.0 |

## What I noticed
- The local model confused LLM tokens with security tokens.
- Both Groq models were much faster than my laptop.
- Ollama runs on my own machine, so prompts don't have to go to a cloud service.

## My choice
I picked Groq gpt-oss-120b for StudyBuddy because it gave the clearest answers and was fast in this small test.