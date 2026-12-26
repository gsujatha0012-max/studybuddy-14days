\# Day 6 – A Chatbot That Remembers



\## What I Learned

\- LLMs are stateless by default.

\- Conversation history helps chatbots remember previous messages.

\- Chat history must be sent with every LLM request.

\- Long conversations increase token usage and latency.

\- Trimming history helps manage context-window usage.

\- System messages help define chatbot personality.



\## Implementation



\### 1. Conversation Memory

Created a terminal chatbot using LangChain message history.



Tested by providing my name and exam date. StudyBuddy successfully remembered these details.



\### 2. History Trimming

Changed the history limit from the last 10 messages to the last 4 messages.



Observed that older information was forgotten after trimming.



\### 3. StudyBuddy Chat Module

Created `studybuddy/chat.py` with:

\- Friendly StudyBuddy persona.

\- Conversation history management.

\- History trimming.

\- Simple explanations and understanding-check questions.



\## Files Created

\- `test\_day06.py`

\- `test\_chat\_module.py`

\- `studybuddy/chat.py`

\- `daily/day06.md`



\## Conclusion

Today, I learned how conversation history gives an LLM short-term memory. I successfully built a StudyBuddy chatbot that maintains conversation context and manages memory through history trimming.



\*\*Day 6 completed successfully!\*\*

