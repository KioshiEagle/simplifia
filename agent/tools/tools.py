from . import rag_tool
from .image_tool import image_tool

tools = [image_tool, rag_tool]
tools_by_name = {tool.name: tool for tool in tools}