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
            {
                "source": doc.metadata.get(
                    "source",
                    "Unknown Source"
                ),

                "preview": doc.metadata.get(
                    "preview",
                    ""
                ),

                "chunk_id": doc.metadata.get(
                    "chunk_id",
                    -1
                )
            }
        )

    return (
        "\n\n".join(context_parts),
        sources,
        docs
    )