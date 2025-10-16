from typing import TypedDict, List, Optional, Literal, Any

class Message(TypedDict):
    role: Literal["user", "assistant", "tool"]
    content: str

class State(TypedDict):
    question: str
    route: Optional[Literal["memory", "research", "both"]]
    memory_hits: List[dict]
    web_hits: List[dict]
    draft: Optional[str]
    answer: Optional[str]
    messages: List[Message]
