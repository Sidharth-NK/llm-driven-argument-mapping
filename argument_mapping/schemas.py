from pydantic import BaseModel
from typing import List, Literal, Optional

class ArgumentNode(BaseModel):
    id: str
    text: str
    type: Literal["claim", "premise", "conclusion"]
    speaker: Optional[str] = None

class ArgumentEdge(BaseModel):
    source: str
    target: str
    relation: Literal["supports", "attacks"]

class ArgumentGraph(BaseModel):
    nodes: List[ArgumentNode]
    edges: List[ArgumentEdge]
