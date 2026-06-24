from src.vectorstore import get_vectorstore


def retrieve_context(
    query,
    k=6
):

    db = get_vectorstore()

    docs = db.similarity_search(
        query=query,
        k=k
    )

    context_parts = []

    sources = []

    for doc in docs:

        context_parts.append(
            doc.page_content
        )

        sources.append(
            doc.metadata.get(
                "source",
                "Unknown Source"
            )
        )

    return (
        "\n\n".join(context_parts),
        list(set(sources)),
        docs
    )