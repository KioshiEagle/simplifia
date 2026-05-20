from langchain_core.messages import HumanMessage

from back.src.agents.MainAgent import MainAgent
from back.src.network import sessions as sessionFile
import base64
import os
path = os.path.abspath(os.getcwd())

agent = MainAgent()


with open("../../assets/img/mise_demeure.png", "rb") as img_file:
    encoded_string = base64.b64encode(img_file.read())

generated_uuid_id = sessionFile.new_session(encoded_string)

result = agent.agent.invoke({
    "messages": [
        HumanMessage(content="I have uploaded a document image. Please explain it.")
    ],
    "uuid": generated_uuid_id,
    "objective": "Extract the text from the document."
})

final_message = result["messages"][-1]
answer = final_message.content if hasattr(final_message, 'content') else str(final_message)
print(answer)