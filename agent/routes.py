import logging

from fastapi import FastAPI
from langchain_core.messages import HumanMessage

from .agents.MainAgent import MainAgent
from .dataclass.dataclass import ImageEndpointBase, ResultType
from .network import sessions as sessionFile

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

agent = MainAgent()

app = FastAPI(title="Simplifia Agent")


@app.post("/image")
def image_endpoint(request: ImageEndpointBase):
    """
    Analyse la photo d'un courrier administratif.
    L'image (base64) est stockée dans une session, puis l'agent l'analyse avec l'OCR et le RAG.
    :param request: ImageEndpointBase contenant l'image encodée en base64.
    :return: la réponse de l'agent et le type de résultat, ou l'erreur rencontrée.
    """
    session_id = None
    try:
        session_id = sessionFile.new_session(request.image_b64)
        logger.info("Nouvelle session d'analyse %s", session_id)

        result = agent.agent.invoke({
            "messages": [
                HumanMessage(content="I have uploaded a document image. Please explain it.")
            ],
            "uuid": session_id,
            "objective": "Extract the text from the document."
        })

        final_message = result["messages"][-1]
        answer = final_message.content if hasattr(final_message, 'content') else str(final_message)
        return {"answer": answer, "type": ResultType.SUCCESS.value}
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return {"type": ResultType.OTHER_ERROR.value, "error": str(e)}
    finally:
        if session_id:
            sessionFile.delete_session(session_id)
