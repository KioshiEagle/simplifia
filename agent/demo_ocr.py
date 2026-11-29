"""Analyse de bout en bout du courrier fictif data/exemples/mise_demeure_photo.png.

Nécessite MISTRAL_API_KEY et OPENAI_API_KEY, ainsi qu'un index construit.
Usage, depuis la racine du dépôt : python -m agent.demo_ocr
"""
import base64

from langchain_core.messages import HumanMessage

from .agents.MainAgent import MainAgent
from .config.config import ROOT_DIR
from .network import sessions as sessionFile

SAMPLE_IMAGE = ROOT_DIR / "data" / "exemples" / "mise_demeure_photo.png"


def main():
    agent = MainAgent()

    encoded_string = base64.b64encode(SAMPLE_IMAGE.read_bytes()).decode()
    session_id = sessionFile.new_session(encoded_string)

    result = agent.agent.invoke({
        "messages": [
            HumanMessage(content="I have uploaded a document image. Please explain it.")
        ],
        "uuid": session_id,
        "objective": "Extract the text from the document."
    })

    final_message = result["messages"][-1]
    answer = final_message.content if hasattr(final_message, 'content') else str(final_message)
    print(answer)


if __name__ == "__main__":
    main()
