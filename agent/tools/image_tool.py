import logging
import os

from dotenv import load_dotenv
from langchain_core.tools import tool
from mistralai.client import Mistral

from ..config.config import OCR_IMAGE_TYPE, OCR_MODEL
from ..network import sessions as sessionFile
from ..network.sessions import ConversationState

logger = logging.getLogger(__name__)

load_dotenv()

mistral_api_key = os.getenv("MISTRAL_API_KEY")

if not mistral_api_key:
    raise ValueError("MISTRAL_API_KEY environment variable is not set. Please set it in your .env file or as an environment variable before running the application.")

ocr = Mistral(api_key=mistral_api_key)


@tool
def image_tool(uuid: str) -> str:
    """
    Analyze and extract text from a user's document image using OCR.

    This tool performs Optical Character Recognition (OCR) on the document image
    provided by the user and returns the extracted text.

    The tool automatically retrieves the image from the user's session based on the provided UUID.
    Always use this tool first when the user provides an image or document to analyze.

    Args:
        uuid (str): The UUID of the user session containing the document image.

    Returns:
        str: The text extracted from the document.
    """
    session: ConversationState = sessionFile.get_session(uuid)
    b64: str = session["image"].image_b64

    if not b64:
        return "No images found for this user session."

    logger.info("OCR en cours")
    extraction = ocr.ocr.process(
        model=OCR_MODEL,
        document={
            "type": "document_url",
            "document_url": f"data:{OCR_IMAGE_TYPE};base64,{b64}"
        }
    )

    if len(extraction.pages) == 0:
        return "No text has been retrieved from the document."
    logger.info("OCR terminé (%d page(s))", len(extraction.pages))
    return extraction.pages[0].markdown
