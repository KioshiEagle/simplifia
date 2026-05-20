import os

from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.tools import tool
from langchain_mistralai import ChatMistralAI
from mistralai.client import Mistral
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings


from back.src.config.config import SUMMARIZE_PROMPT, KEYWORDS_KEYWORDS_RAG_PROMPT, MODEL

SONL_PATH = "./back/src/index_data/files"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

CHROMA_DB_PATH = "../../assets/chroma_db"
COLLECTION_NAME = "rag_collection"

EMBEDDING_MODEL = "text-embedding-3-large"
KEY = os.getenv("OPENAI_API_KEY")

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

def get_vectorstore():
    """
    Initialise la base Chroma.
    Si elle existe déjà → chargement
    Sinon → création vide
    """

    os.makedirs(CHROMA_DB_PATH, exist_ok=True)

    vectordb = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_DB_PATH,
        embedding_function=embeddings
    )

    return vectordb

load_dotenv()
mistral_api_key = os.getenv("MISTRAL_API_KEY")



llm = ChatMistralAI(api_key=mistral_api_key, model=MODEL)
vector_store = get_vectorstore()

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

    sentence : AIMessage = llm.invoke(messages)

    print(sentence)
    
    resume = sentence.content
    retrieved_docs = vector_store.similarity_search(resume, k=3)
    serialized = "\n\n".join(
        (f"Source: {doc.metadata}\nContent: {doc.page_content}\n\n\n")
        for doc in retrieved_docs
    )
    return serialized, retrieved_docs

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
