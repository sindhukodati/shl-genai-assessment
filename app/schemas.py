from pydantic import BaseModel
from typing import List

class QueryRequest(BaseModel):
    query: str

class Assessment(BaseModel):
    name: str
    url: str
    description: str
    duration: int
    remote_support: str
    test_type: List[str]
