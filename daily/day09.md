\# Day 9 – Text Splitting and Embeddings



\## What I Learned

\- Why documents are split into smaller chunks.

\- How RecursiveCharacterTextSplitter works.

\- What chunk size and overlap mean.

\- How embeddings represent the meaning of text.

\- How cosine similarity measures the similarity between two sentences.



\## Challenge 1: Chunking Results



| Chunk Size | Chunk Overlap | Total Chunks |

|---:|---:|---:|

| 300 | 200 | 9 |

| 1000 | 200 | 3 |

| 2000 | 200 | 3 |



\## Observation

\- Smaller chunk sizes create more chunks.

\- Larger chunk sizes create fewer chunks.

\- I selected a chunk size of 1000 with an overlap of 200 for StudyBuddy.

\- This provides a balance between chunk size and context preservation.



\## Challenge 2: Embeddings and Cosine Similarity



Used Hugging Face model: `sentence-transformers/all-MiniLM-L6-v2`



\### Similarity Scores



| Sentence Pair | Similarity |

|---|---:|

| AI – Machine Learning | 0.6299 |

| AI – Deep Learning | 0.4870 |

| AI – Cooking | 0.1924 |

| AI – Plants | 0.0320 |

| AI – Football | 0.0864 |

| Machine Learning – Deep Learning | 0.5467 |

| Machine Learning – Cooking | 0.1402 |

| Machine Learning – Plants | 0.0861 |

| Machine Learning – Football | 0.0465 |

| Deep Learning – Cooking | 0.1205 |

| Deep Learning – Plants | 0.0639 |

| Deep Learning – Football | 0.0184 |

| Cooking – Plants | 0.0262 |

| Cooking – Football | 0.1118 |

| Plants – Football | 0.0541 |



\## Project Task

Created `studybuddy/kb.py` with:

\- `split\_docs(docs)` – splits documents into chunks.

\- `get\_embeddings()` – creates Hugging Face embeddings.



Test Results:

\- Total chunks: 3

\- Embedding dimensions: 384



\## Conclusion

Related AI and Machine Learning sentences showed higher similarity scores than unrelated sentences. I learned how text splitting and embeddings help prepare documents for semantic search.

