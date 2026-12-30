
documents = [
    "Python is a programming language.",
    "FastAPI is a Python framework for building APIs.",
    "RAG means Retrieval Augmented Generation.",
    "Machine learning allows computers to learn from data.",
    "Embeddings represent text as numerical vectors."
]


def retrieve_documents(question):

    question_words = question.lower().split()

    results = []

    for doc in documents:

        score = 0

        for word in question_words:
            if word in doc.lower():
                score += 1

        if score > 0:
            results.append(doc)

    return results


def ask_question(question):

    results = retrieve_documents(question)

    if not results:
        return "No relevant information found."

    context = " ".join(results)

    answer = f"Relevant information: {context}"

    return answer
