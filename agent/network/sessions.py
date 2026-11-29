import uuid
from typing import Annotated, Dict, List, TypedDict

from langgraph.graph import add_messages

from ..dataclass.dataclass import ImageEndpointBase


class ConversationState(TypedDict):
    image: ImageEndpointBase
    messages: Annotated[List, add_messages]
    llm_calls: int
    uuid: str  # Identifiant de session, transmis aux outils
    objective: str


sessions: Dict[str, ConversationState] = {}


def new_session(image_b64: str) -> str:
    """Crée une session contenant l'image et renvoie son identifiant."""
    session_id = str(uuid.uuid4())
    image = ImageEndpointBase(image_b64=image_b64)
    sessions[session_id] = {
        "image": image,
        "messages": [],
        "llm_calls": 0,
        "uuid": session_id,
        "objective": "Extract the text from the document.",
    }
    return session_id


def get_session(session_id: str) -> ConversationState:
    """Renvoie la session associée à l'identifiant."""
    return sessions[session_id]


def delete_session(session_id: str) -> None:
    """Supprime la session (et l'image du courrier) une fois l'analyse terminée."""
    sessions.pop(session_id, None)
