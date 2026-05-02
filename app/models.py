from pydantic import BaseModel
from typing import List

class QueryRequest(BaseModel):
    query: str

class Source(BaseModel):
    text: str
    metadata: dict

class QueryResponse(BaseModel):
    answer: str
    sources: List[Source]
