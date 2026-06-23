from pathlib import Path
import json

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


def load_pdfs(pdf_folder="data/pdfs"):

    documents = []

    pdf_folder = Path(pdf_folder)

    if not pdf_folder.exists():
        print(f"Folder not found: {pdf_folder}")
        return documents

    for pdf in pdf_folder.glob("*.pdf"):

        try:

            loader = PyPDFLoader(str(pdf))

            docs = loader.load()

            documents.extend(docs)

            print(f"Loaded PDF: {pdf.name}")

        except Exception as e:

            print(f"Failed PDF: {pdf.name}")
            print(e)

    return documents


def load_json(json_path):

    documents = []

    path = Path(json_path)

    if not path.exists():
        print(f"File not found: {json_path}")
        return documents

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):

        for item in data:

            documents.append(
                Document(
                    page_content=str(item),
                    metadata={
                        "source": str(path.name)
                    }
                )
            )

    elif isinstance(data, dict):

        documents.append(
            Document(
                page_content=json.dumps(
                    data,
                    ensure_ascii=False,
                    indent=2
                ),
                metadata={
                    "source": str(path.name)
                }
            )
        )

    return documents