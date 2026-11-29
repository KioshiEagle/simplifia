from enum import Enum

from pydantic import BaseModel


class ImageEndpointBase(BaseModel):
    image_b64: str  # Image encodée en base64


class ResultType(Enum):
    SUCCESS = "success"
    OTHER_ERROR = "other_error"
