import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

def get_llm():
    load_dotenv()
    return ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        temperature=0.3
    )