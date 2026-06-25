import json


def load_catalog():

    with open(
        "generated_data/program_catalog.json",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def get_masters():

    return load_catalog().get(
        "masters",
        []
    )


def get_special_programs():

    return load_catalog().get(
        "special_programs",
        []
    )


def get_english_programs():

    return [

        p

        for p in get_special_programs()

        if p.get("language")
        == "English"
    ]


def get_programs_by_ects(
    ects
):

    results = []

    for p in get_special_programs():

        if p.get("ects") == ects:

            results.append(p)

    return results