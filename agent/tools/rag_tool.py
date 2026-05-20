import os

from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.tools import tool
from langchain_mistralai import ChatMistralAI
from mistralai.client import Mistral

from back.src.config.config import SUMMARIZE_PROMPT, KEYWORDS_KEYWORDS_RAG_PROMPT, MODEL
import back.src.index_data.indexing as ind

load_dotenv()
mistral_api_key = os.getenv("MISTRAL_API_KEY")

llm = ChatMistralAI(api_key=mistral_api_key, model=MODEL)
vector_store = ind.get_vectorstore()

def prepare_for_rag(original_text):
    """
    Extract keywords for RAG from the document text
    """

    sys_msg = SystemMessage (content=KEYWORDS_KEYWORDS_RAG_PROMPT)
    human_message = HumanMessage(content="The document is: " + original_text)

    messages = [
        sys_msg,
        human_message
    ]

    sentence = llm.invoke(messages)

    print(sentence)
    
    resume = sentence
    retrieved_docs = vector_store.similarity_search(resume, k=3)
    serialized = "\n\n".join(
        (f"Source: {doc.metadata}\nContent: {doc.page_content}\n\n\n")
        for doc in retrieved_docs
    )
    return serialized, retrieved_docs
    

def prepare_for_rag():
    # Résumé de l'extraction du document

    # Sélection de N questions à poser au rag
        # Pour chaque question, plongement vectoriel
        # Chercher dans espace vectorisé par RAG
        # Ajouter réponse retrieval dans une liste de sources

    # Renvoyer liste de sources
    return "Test"

def plongement_vectoriel():
    pass

def retrieval():
    pass

@tool
def rag_tool(text_extraction):
    """
    Perform Retrieval-Augmented Generation (RAG) based on the extracted text from a document.
    This tool allows to get more information about the extracted text.

    Args:
        text_extraction (str): The text extracted from the document image provided by the user.

    Returns:
        str: A summary of related information about the extracted text.
    """
    return prepare_for_rag(original_text=text_extraction)
