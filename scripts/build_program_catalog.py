import json
from pathlib import Path

catalog = {
    "masters": [
        {
            "program_name": "Elektrotechnik",
            "degree": "Master"
        },
        {
            "program_name": "Energie-Betriebsmanagement",
            "degree": "Master"
        },
        {
            "program_name": "Energie-, Gebäude- und Umweltmanagement",
            "degree": "Master"
        },
        {
            "program_name": "Informatik",
            "degree": "Master"
        },
        {
            "program_name": "Informatik (Fernstudiengang)",
            "degree": "Master"
        },
        {
            "program_name": "Landwirtschaft und Umwelt",
            "degree": "Master"
        },
        {
            "program_name": "Maschinenbau",
            "degree": "Master"
        },
        {
            "program_name": "Prozesstechnik",
            "degree": "Master"
        },
        {
            "program_name": "Wirtschaftsingenieurwesen",
            "degree": "Master"
        }
    ],
    "special_programs": [
        {
            "program_name": "Computer Science",
            "degree": "Master of Science",
            "language": "English",
            "duration": "3 semesters",
            "ects": 90,
            "tuition": "None",
            "semester_fee": "230 EUR",
            "source": "THB-DAAD.pdf"
        }
    ]
}

Path("generated_data").mkdir(
    exist_ok=True
)

with open(
    "generated_data/program_catalog.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        catalog,
        f,
        indent=2,
        ensure_ascii=False
    )

print("Program catalog generated.")