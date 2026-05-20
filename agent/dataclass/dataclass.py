from enum import Enum
from typing import List

from pydantic import BaseModel

"""

ENDPOINTS

"""
class MainEndpointBase(BaseModel):
    uuid: str
    question: str

class ImageEndpointBase(BaseModel):
    image_b64: str  # Base64 encoded image data

class DataEndpointBase(BaseModel):
    uuid: str

class ResultType(Enum):
    SUCCESS = "success"
    REGISTERED = "registered"
    OTHER_ERROR = "other_error"
    KEY_ERROR = "key_error"