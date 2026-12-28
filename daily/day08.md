\# Day 8 – Document Loading and Summarization



\## What I Learned

\- Loaded PDF and text files using LangChain document loaders.

\- Loaded a web page using WebBaseLoader.

\- Learned how to extract document content and metadata.

\- Practiced Stuff and Map-Reduce summarization methods.

\- Compared execution time of both methods.



\## Document Loading Results

\- Total local documents loaded: 3

\- PDF file: AI\_Notes.pdf

\- Text files: AI\_Notes.txt and my\_notes.txt

\- Web document: Large Language Model Wikipedia page



\## Summarization Comparison



| Method | Execution Time |

|---|---:|

| Stuff | 0.95 seconds |

| Map-Reduce | 1.33 seconds |



\## Observation

\- Stuff method was faster in my experiment.

\- Map-Reduce took more time because it summarizes document sections and combines the results.

\- The PDF used in this experiment contains only one page. Map-Reduce can be more useful for longer documents.



\## Conclusion

Today, I learned how to load PDF, text, and web documents and summarize their content using LangChain. I also compared Stuff and Map-Reduce methods.

