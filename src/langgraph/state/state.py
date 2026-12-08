from typing import Annotated, Any
from typing_extensions import NotRequired, TypedDict
from langgraph.graph.message import add_messages


class State(TypedDict):
    messages: Annotated[list, add_messages]
    timeframe: NotRequired[str]
    news_data: NotRequired[list[dict[str, Any]]]
    summary: NotRequired[str]
    filename: NotRequired[str]