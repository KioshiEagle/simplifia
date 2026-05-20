import os
from dotenv import load_dotenv

from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.tools import tool
from langchain_mistralai import ChatMistralAI
from mistralai.client import Mistral

from ..network import sessions as sessionFile
from ..network.sessions import ConversationState

from ..config.config import OCR_MODEL, OCR_PROMPT, OCR_IMAGE_TYPE, MODEL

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
    provided by the user and returns both the extracted text and a summary of the document content.

    The tool automatically retrieves the image from the user's session based on the provided UUID.
    Always use this tool first when the user provides an image or document to analyze.

    Args:
        uuid (str): The UUID of the user session containing the document image.

    Returns:
        str: A summary of the document content and extracted text.
    """
    # sessions stores a dict mapping uuid -> ConversationState (a dict-like object)
    session: ConversationState = sessionFile.get_session(uuid)
    # session["image"] is an ImageEndpointBase instance (pydantic BaseModel)
    b64: str = session["image"].image_b64
    print("===")
    print("OCR en cours")
    print("===")


    if b64 == "" or b64 is None:
        return "No images found for this user session."
    else:
        """
        OCR
        """
        system_message = SystemMessage(
            content=OCR_PROMPT
        )

        # messages = [system_message, human_message]
        extraction = ocr.ocr.process(
            model=OCR_MODEL,
            document={
                "type": "document_url",
                "document_url": f"data:{OCR_IMAGE_TYPE};base64,{b64}"
            }
        )
        # extraction = str(vlm.invoke(messages))

        if len(extraction.pages) == 0:
            return "No text has been retrieved from the document."
        else:
            print("OCR fini")
            print(f"Texte\n {extraction.pages[0].markdown}")
            return extraction.pages[0].markdown