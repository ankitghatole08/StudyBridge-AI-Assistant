import json
from pathlib import Path


CHAT_FILE = (
    "generated_data/chat_history.json"
)


def get_chat_history(
    messages,
    limit=5
):

    history = []

    for msg in messages[-limit:]:

        history.append(
            f"{msg['role']}: "
            f"{msg['content']}"
        )

    return "\n".join(
        history
    )


def save_chat(
    messages
):

    with open(
        CHAT_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            messages,
            f,
            indent=4,
            ensure_ascii=False
        )


def load_chat():

    path = Path(
        CHAT_FILE
    )

    if not path.exists():

        return []

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)