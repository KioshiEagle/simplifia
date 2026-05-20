import os
import time

from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.tools import tool
from langchain_mistralai import ChatMistralAI
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings


from ..config.config import SUMMARIZE_PROMPT, KEYWORDS_KEYWORDS_RAG_PROMPT, MODEL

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


# Initialize ChatMistralAI with timeout configuration
# timeout: 300 seconds (5 minutes) to handle slow API responses
llm = ChatMistralAI(
    model=MODEL,
    timeout=120,  # 5 minutes timeout for API calls
)
vector_store = get_vectorstore()

def prepare_for_rag(original_text: str, max_retries: int = 3) -> str:
    """
    Extract keywords for RAG from the document text
    """

    sys_msg = SystemMessage (content=KEYWORDS_KEYWORDS_RAG_PROMPT)
    human_message = HumanMessage(content="The document is: " + original_text)

    messages = [
        sys_msg,
        human_message
    ]

    # Retry logic with exponential backoff
    last_error = None
    for attempt in range(max_retries):
        try:
            print(f"Attempting to call Mistral API (attempt {attempt + 1}/{max_retries})...")
            sentence: AIMessage = llm.invoke(messages)
            print(f"✓ Mistral API call successful on attempt {attempt + 1}")
            print(sentence)

            resume = sentence.content
            retrieved_docs = vector_store.similarity_search(str(resume), k=3)
            serialized = "\n\n".join(
                (f"Source: {doc.metadata}\nContent: {doc.page_content}\n\n\n")
                for doc in retrieved_docs
            )
            print("✓ RAG process completed successfully")
            return serialized

        except Exception as e:
            last_error = e
            error_type = type(e).__name__
            print(f"✗ Attempt {attempt + 1} failed with {error_type}: {str(e)}")

            # Don't retry on certain errors
            if "InvalidRequest" in error_type or "AuthenticationError" in error_type:
                print(f"Fatal error, not retrying: {error_type}")
                raise

            # If this isn't the last attempt, wait before retrying
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s
                print(f"Waiting {wait_time} seconds before retry...")
                time.sleep(wait_time)

    # All retries failed
    raise RuntimeError(
        f"Failed to get RAG response after {max_retries} attempts. "
        f"Last error: {type(last_error).__name__}: {str(last_error)}"
    )

@tool
def rag_tool(text_extraction):
    """
    Perform Retrieval-Augmented Generation (RAG) based on the extracted text from a document.
    This tool allows to get more information about the extracted text.

    Args:
        text_extraction (str): The text extracted from the document image provided by the user.

    Returns:
        str: A serialized summary of all information about the extracted text.
    """
    print("==")
    print("RAG tool")
    print("==")
    return prepare_for_rag(original_text=text_extraction)
