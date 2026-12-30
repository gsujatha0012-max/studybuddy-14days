\# Day 10 – Vector Stores and Retrievers



\## What I Learned

\- What vector stores and vector databases are.

\- How semantic search finds relevant content by meaning.

\- How Chroma stores document chunks and embeddings.

\- How retrievers return relevant document passages.

\- Difference between normal similarity search and MMR.



\## Project Task

Created `studybuddy/kb.py` with:

\- `split\_docs(docs)`

\- `get\_embeddings()`

\- `build\_index()`

\- `get\_retriever()`



Used Chroma with persistent storage in `chroma\_db/`.



Total stored chunks: 3



\## Challenge 1: Five Search Questions



| Question | Relevant Source |

|---|---|

| What is Artificial Intelligence? | AI\_Notes.pdf |

| How does Machine Learning work? | AI\_Notes.pdf |

| What is Deep Learning? | AI\_Notes.pdf |

| What are Large Language Models? | my\_notes.txt |

| How is Generative AI used? | AI notes retrieved; exact passage needs verification |



\## Challenge 2: k Comparison



| Setting | Results |

|---|---:|

| k = 2 | 2 chunks |

| k = 6 | 3 chunks |



Observation: When k=6, only 3 chunks were returned because the knowledge base contains 3 chunks.



\## Challenge 3: Normal Search vs MMR



\- Normal Search returned 3 chunks.

\- MMR Search returned 3 chunks.

\- Both methods returned the same results in my experiment.



Observation: MMR aims to return relevant but less repetitive results. In this small dataset, both methods returned the same chunks.



\## Conclusion

Today, I learned how to create a persistent Chroma vector store and search documents using semantic search. I also tested different k values and compared Normal Search with MMR.

