from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

class AssistantState(TypedDict):
    user_input: str | None
    route: str | None
    messages: Annotated[list, add_messages]
    final_response: str | None