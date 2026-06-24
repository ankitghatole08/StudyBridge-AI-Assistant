import json


def load_catalog():

    with open(
        "generated_data/program_catalog.json",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def get_masters():

    return load_catalog()["masters"]


def get_bachelors():

    catalog = load_catalog()

    return catalog.get(
        "bachelors",
        []
    )


def get_special_programs():

    return load_catalog()["special_programs"]


def get_english_programs():

    programs = []

    for p in get_special_programs():

        if p.get("language") == "English":

            programs.append(p)

    return programs