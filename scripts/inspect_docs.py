import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

from langchain_community.document_loaders import PyPDFLoader

FILES = [
    "data/pdfs/thb-study-programs.pdf",
    "data/pdfs/THB-DAAD.pdf"
]

for file in FILES:

    print("\n" + "=" * 80)
    print(file)
    print("=" * 80)

    loader = PyPDFLoader(file)

    docs = loader.load()

    text = ""

    for doc in docs[:5]:
        text += doc.page_content

    print(text[:50000000])