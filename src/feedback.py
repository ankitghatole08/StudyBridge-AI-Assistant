import json
from pathlib import Path


FEEDBACK_FILE = (
    "generated_data/feedback.json"
)


def save_feedback(
    question,
    answer,
    rating
):

    path = Path(
        FEEDBACK_FILE
    )

    if path.exists():

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

    else:

        data = []

    data.append(
        {
            "question": question,
            "answer": answer,
            "rating": rating
        }
    )

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )