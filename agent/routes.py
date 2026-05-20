import logging
import shutil
from fastapi import FastAPI
from langchain_core.messages import HumanMessage
from .dataclass.dataclass import DataEndpointBase, MainEndpointBase, \
    ImageEndpointBase, ResultType
from .agents.MainAgent import MainAgent
from .network import sessions as sessionFile
import os

"""
Keeping cache clean at every startup to prevent high storage usage.
"""
def clean_cache():
    audio_cache = 'temp/cache/audio/'
    image_cache = 'temp/cache/image/'
    for folder in [audio_cache, image_cache]:
        if os.path.exists(folder):
            shutil.rmtree(folder)
        os.makedirs(folder)

clean_cache()

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

agent = MainAgent()

app = FastAPI()
dirname = os.path.dirname(__file__)

@app.post("/ask")
def main_endpoint(request: MainEndpointBase):
    """
    Main endpoint to ask the LLM a question.
    :param request: MainEndpointBase containing the session UUID and the user's question.
    :return: A JSON response containing the answer and the result type, depending on the success or failure of the operation.
    """
    #
    # try:
    #     # Invoke the agent with the user's question
    #     logger.debug(f"Invoking agent for question: {request.question}")
    #     result = agent.agent.invoke({
    #         "messages": [HumanMessage(content=request.question)],
    #     })
    #
    #     # Extract the final answer from the agent's messages
    #     final_message = result["messages"][-1]
    #     answer = final_message.content if hasattr(final_message, 'content') else str(final_message)
    #
    #     return {"answer": answer, "type": ResultType.SUCCESS.value}
    # except Exception as e:
    #     logger.error(f"Error processing request: {str(e)}")
    #     return {"type": ResultType.OTHER_ERROR.value, "error": str(e)}

@app.post("/image")
def image_endpoint(request: ImageEndpointBase):
    """
    Endpoint to receive an image from the user.
    The image is sent as a base64 encoded string and saved to disk for later retrieval by the image_tool.
    :param request: ImageEndpointBase containing the session UUID and the base64 encoded image data.
    :return: A JSON response indicating the success or failure of the operation, along with any relevant error messages.
    """
    try:
        # image_dir = os.path.join(dirname, f"temp/cache/image/{request.uuid}")
        #
        # number_of_files_in_dir = 0
        # if not os.path.exists(image_dir):
        #     os.makedirs(image_dir)
        # else:
        #     number_of_files_in_dir = len(os.listdir(image_dir))
        #
        # logger.debug(f"Writing image data to {image_dir}")
        # decoded_data = base64.b64decode(request.image_data)
        # with open(os.path.join(image_dir, f"{number_of_files_in_dir}.jpeg"), "wb") as f:
        #     f.write(decoded_data)
        print("==============")
        print("J'ai reçu une requête")
        print("==============")

        generated_uuid_id = sessionFile.new_session(request.image_b64)
        if generated_uuid_id != "":
            logger.debug(f"dGenerated new session UUID: {generated_uuid_id}")
        else:
            logger.error(f"Error generating new session UUID. UUID empty.")

        logger.debug(f"Invoking agent for image: {request.image_b64}")
        print("Lancement IA")
        result = agent.agent.invoke({
            "messages": [
                HumanMessage(content="I have uploaded a document image. Please explain it.")
            ],
            "uuid": generated_uuid_id,
            "objective": "Extract the text from the document."
        })

        final_message = result["messages"][-1]
        print("IA a répondu")
        answer = final_message.content if hasattr(final_message, 'content') else str(final_message)
        print("Réponse IA")
        return {"answer": answer, "type": ResultType.SUCCESS.value}
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return {"type": ResultType.OTHER_ERROR.value, "error": str(e)}