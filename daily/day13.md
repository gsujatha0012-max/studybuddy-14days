\# Day 13 – Building My First AI Agent in n8n



\## What I Learned

\- An AI Agent can choose tools based on the user's question.

\- Chat Model acts as the agent's brain.

\- Simple Memory stores recent conversation context.

\- Wikipedia retrieves background information.

\- Calculator performs arithmetic.



\## Workflow

Chat Trigger → AI Agent



Connected components:

\- Groq/OpenAI Chat Model

\- Simple Memory (Context Window: 5)

\- Wikipedia Tool

\- Calculator Tool



\## System Message

StudyBuddy is a friendly AI study assistant for beginners. It uses Wikipedia for facts and dates, Calculator for arithmetic, gives beginner-friendly explanations under 150 words, and ends with a check-your-understanding question.



\## Tests

1\. Introduced the topic: Attention mechanisms.

2\. Asked about the Transformer paper using Wikipedia.

3\. Calculated 512 × 512 = 262,144 using Calculator.

4\. Tested memory by asking which topic was mentioned earlier.



\## Conclusion

Built and tested StudyBuddy AI Agent using n8n, with memory and external tools.

