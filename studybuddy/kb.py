from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from studybuddy.loaders import load_all


def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_documents(docs)


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def build_index():
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory="./chroma_db"
    )

    if not store.get(limit=1)["ids"]:
        docs = split_docs(load_all("data"))
        store.add_documents(docs)

    return store


def get_retriever():
    store = build_index()
    return store.as_retriever(search_kwargs={"k": 4})