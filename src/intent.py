def classify_intent(question):

    q = question.lower()

    if (
        "master" in q
        or "bachelor" in q
        or "program" in q
        or "course" in q
    ):
        return "catalog"

    if (
        "english" in q
        and (
            "program" in q
            or "course" in q
        )
    ):
        return "english_programs"

    if "ects" in q:
        return "ects"

    return "rag"