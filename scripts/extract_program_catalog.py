import json
from pathlib import Path
import re


PDF_FOLDER = Path("data/pdfs")

catalog = []


MASTER_KEYWORDS = [
    "msc",
    "master",
    "masters",
    "me-"
]

BACHELOR_KEYWORDS = [
    "bsc",
    "bachelor",
    "be-"
]


for pdf in PDF_FOLDER.glob("*.pdf"):

    filename = pdf.stem

    lower = filename.lower()

    degree = "Unknown"

    if any(k in lower for k in MASTER_KEYWORDS):
        degree = "Master"

    elif any(k in lower for k in BACHELOR_KEYWORDS):
        degree = "Bachelor"

    program_name = re.sub(
        r"^(msc|bsc|be|me)[-_ ]*",
        "",
        filename,
        flags=re.IGNORECASE
    )

    program_name = program_name.replace(
        "-",
        " "
    )

    catalog.append(
        {
            "program_name": program_name,
            "degree": degree,
            "source": pdf.name
        }
    )

output_path = (
    Path("generated_data")
    / "program_catalog.json"
)

with open(
    output_path,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        catalog,
        f,
        indent=2,
        ensure_ascii=False
    )

print(
    f"Saved {len(catalog)} programs"
)