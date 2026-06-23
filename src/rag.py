from src.vectorstore import get_vectorstore


def retrieve_context(query, k=4):

    db = get_vectorstore()

    docs = db.similarity_search(
        query=query,
        k=k
    )

    context = []

    sources = []

    for doc in docs:

        context.append(doc.page_content)

        source = doc.metadata.get(
            "source",
            "Unknown Source"
        )

        sources.append(source)

    return "\n\n".join(context), list(set(sources))