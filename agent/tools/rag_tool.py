import indexing as ind

vector_store = ind.get_vectorstore()

def prepare_for_rag():
    # Résumé de l'extraction du document

    # Sélection de N questions à poser au rag
        # Pour chaque question, plongement vectoriel
        # Chercher dans espace vectorisé par RAG
        # Ajouter réponse retrieval dans une liste de sources

    # Renvoyer liste de sources
    pass

def plongement_vectoriel():
    pass

def retrieval():
    pass

def rag(text_extraction):
    """
        Get the description of what the user sees, the research is based on the user's UUID.

        Args:
            uuid (str): The UUID of the user session.
            additionalContext (str): Additional context that can be used to enhance the image description.
    """

    resume = ""
    retrieved_docs = vector_store.similarity_search(resume, k=3)
    serialized = "\n\n".join(
        (f"Source: {doc.metadata}\nContent: {doc.page_content}\n\n\n")
        for doc in retrieved_docs
    )
    return serialized, retrieved_docs