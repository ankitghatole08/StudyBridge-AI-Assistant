import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.loader import load_pdfs
from src.loader import load_json
from src.vectorstore import get_embedding_model

from langchain_chroma import Chroma


print("Loading documents...")

documents = []

documents.extend(load_pdfs())

documents.extend(
    load_json(
        "data/website_data_en.json"
    )
)

print(f"Loaded {len(documents)} documents")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

chunks = splitter.split_documents(
    documents
)

print(f"Created {len(chunks)} chunks")

embeddings = get_embedding_model()

db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db"
)

print("Vector DB created successfully")