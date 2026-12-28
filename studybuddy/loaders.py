from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_all(folder):
    documents = []
    folder_path = Path(folder)

    for pdf_file in folder_path.glob("*.pdf"):
        documents.extend(PyPDFLoader(str(pdf_file)).load())

    for text_file in folder_path.glob("*.txt"):
        documents.extend(
            TextLoader(str(text_file), encoding="utf-8").load()
        )

    return documents