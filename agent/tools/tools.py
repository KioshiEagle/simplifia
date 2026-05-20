from back.src.tools.image_tool import image_tool
from back.src.tools.rag_tool import rag_tool

tools = [image_tool, rag_tool]
tools_by_name = {tool.name: tool for tool in tools}