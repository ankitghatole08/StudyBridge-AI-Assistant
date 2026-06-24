def get_chat_history(messages, limit=6):

    history = []

    for msg in messages[-limit:]:

        role = msg["role"]

        content = msg["content"]

        history.append(
            f"{role.upper()}: {content}"
        )

    return "\n".join(history)