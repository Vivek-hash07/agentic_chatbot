

from langgraph.graph import START, END, StateGraph
from src.langgraph.state.state import State
from src.langgraph.nodes.basic_chatbot_node import basicChatbotNode
from src.langgraph.tools.search_tool import get_tools, create_tool_node
from langgraph.prebuilt import tools_condition
from src.langgraph.nodes.chatbot_with_tool_node import ChatbotWithToolsNode
from src.langgraph.nodes.ai_news_node import AiNewsNode


class GraphBuilder:
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)

    def basic_chatbot_build_graph(self):
        self.basic_chatbot_node = basicChatbotNode(self.llm)
        self.graph_builder.add_node("chatbot", self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_edge("chatbot", END)

    def chatbot_with_tools_build_graph(self):
        tools = get_tools()
        tool_node = create_tool_node(tools)
        llm = self.llm

        obj_chatbot_with_node = ChatbotWithToolsNode(llm)
        chatbot_node = obj_chatbot_with_node.create_chatbot(tools)


        self.graph_builder.add_node("chatbot", chatbot_node)
        self.graph_builder.add_node("tools", tool_node)
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_conditional_edges("chatbot", tools_condition)
        self.graph_builder.add_edge("tools", "chatbot")
        self.graph_builder.add_edge("chatbot", END)

    def ai_news_summarizer_build_graph(self):
        ai_news = AiNewsNode(self.llm)

        self.graph_builder.add_node("fetch news", ai_news.fetch_news)
        self.graph_builder.add_node("summarize", ai_news.summarize_news)
        self.graph_builder.add_node("save_result", ai_news.save_results)

        self.graph_builder.set_entry_point("fetch news")
        self.graph_builder.add_edge("fetch news", "summarize")
        self.graph_builder.add_edge("summarize", "save_result")
        self.graph_builder.add_edge("save_result", END)


    def setup_graph(self, usecase):
        if usecase.strip().casefold().replace(" ", "_") == "basic_chatbot":
            self.basic_chatbot_build_graph()
        elif usecase.strip().casefold().replace(" ", "_") == "chatbot_with_tools":
            self.chatbot_with_tools_build_graph()   
        elif usecase.strip().casefold().replace(" ", "_") == "ai_news_summarizer":
            self.ai_news_summarizer_build_graph()
        else:
            raise ValueError(f"Unsupported use case: {usecase}")

        return self.graph_builder.compile()