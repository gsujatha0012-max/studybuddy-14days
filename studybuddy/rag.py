from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


retriever = get_retriever()


rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy, a helpful study assistant. "
        "Answer only using the provided context. "
        "If the answer is not available in the context, "
        "say exactly: I don't know from these notes. "
"When you don't know, do not mention any sources. "
"Do not make up information. "
"For answers found in the context, mention the source file and page number.\n\n"
        "Context:\n{context}"
    ),
    ("human", "{question}")
])


def format_docs(docs):
    return "\n\n".join(
        f"[Source: {d.metadata.get('source')} | "
        f"Page: {d.metadata.get('page', 'N/A')}]\n"
        f"{d.page_content}"
        for d in docs
    )


rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)