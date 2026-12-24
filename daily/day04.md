\# Day 4 – Prompt Templates and Your First Chain



\## 1. What I Learned

\- Prompt templates use variables like `{topic}` and `{level}`.

\- LCEL connects steps using the pipe (`|`) operator.

\- StrOutputParser converts AI responses into plain text.

\- `.batch()` runs multiple inputs together.

\- Workflows follow predefined steps, while agents can decide which steps to take.



\## 2. Explain Chain

Created an `explain\_chain` to explain topics at a selected learning level.



\## 3. Study Chain

Created a two-step workflow:

1\. Explain the given topic.

2\. Convert the explanation into three revision points.



\## 4. Topics Tested

\- Tokens

\- LLM Temperature

\- Context Window



\## 5. Result

Successfully tested both chains. The batch operation generated three revision points for each topic.



\## 6. Conclusion

Learned how to build reusable AI workflows using LangChain prompt templates and LCEL.



Day 4 completed successfully!

