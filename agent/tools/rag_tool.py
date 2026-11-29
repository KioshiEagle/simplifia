import logging
import time

from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.tools import tool
from langchain_mistralai import ChatMistralAI


from ..config.config import KEYWORDS_KEYWORDS_RAG_PROMPT, MODEL
from ..index_data.indexing import get_vectorstore

logger = logging.getLogger(__name__)

load_dotenv()


# Délai généreux : l'API Mistral peut être lente
llm = ChatMistralAI(
    model=MODEL,
    timeout=120,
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
            sentence: AIMessage = llm.invoke(messages)

            resume = sentence.content
            retrieved_docs = vector_store.similarity_search(str(resume), k=3)
            serialized = "\n\n".join(
                (f"Source: {doc.metadata}\nContent: {doc.page_content}\n\n\n")
                for doc in retrieved_docs
            )
            return serialized

        except Exception as e:
            last_error = e
            error_type = type(e).__name__
            logger.warning(f"Attempt {attempt + 1} failed with {error_type}: {str(e)}")

            # Don't retry on certain errors
            if "InvalidRequest" in error_type or "AuthenticationError" in error_type:
                logger.error(f"Fatal error, not retrying: {error_type}")
                raise

            # If this isn't the last attempt, wait before retrying
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # attente exponentielle : 1 s, 2 s, 4 s
                logger.info(f"Waiting {wait_time} seconds before retry...")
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
    return prepare_for_rag(original_text=text_extraction)
