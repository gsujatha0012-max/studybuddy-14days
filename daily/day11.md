\# Day 11 – Build a RAG Chatbot With Sources



\## What I Learned

\- Difference between closed-book and open-book LLMs.

\- RAG: Retrieve, Augment and Generate.

\- Grounding answers using retrieved context.

\- Displaying source files and page numbers.

\- Handling questions not covered by documents.



\## Challenge Results

\- Tested 5 questions answerable from my notes.

\- All 5 questions received answers with sources.

\- Tested 2 questions outside my notes.

\- Both correctly returned "I don't know from these notes."



\## Project Work

\- Created studybuddy/rag.py.

\- Built a RAG chain using LangChain and Chroma.

\- Added Ask My Notes feature to the Streamlit app.

\- Displayed answers and source references.



\## StudyBuddy v0.2

StudyBuddy can now answer questions from uploaded study notes using RAG and show the source information.



\## Conclusion

I successfully built a RAG chatbot that answers from my documents and avoids making up answers when information is unavailable.

