import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage

class DisplayResultSteamlit:
    def __init__(self, usecase, graph, user_message, timeframe=None):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message
        self.timeframe = timeframe

    def display_result_on_ui(self):
        usecase = self.usecase.strip().casefold().replace(" ", "_")
        if usecase not in {"basic_chatbot", "chatbot_with_tools", "ai_news_summarizer"}:
            raise ValueError(f"Unsupported use case: {self.usecase}")

        graph_input = {"messages": [("user", self.user_message)]}
        if usecase == "ai_news_summarizer":
            if not self.timeframe:
                raise ValueError("A timeframe is required for the AI news summarizer.")
            graph_input["timeframe"] = self.timeframe

        result = self.graph.invoke(graph_input)
        for message in result["messages"]:
            if isinstance(message, HumanMessage):
                role = "user"
            elif isinstance(message, AIMessage):
                role = "assistant"
            else:
                continue

            if not message.content:
                continue

            with st.chat_message(role):
                st.write(message.content)

        if usecase == "ai_news_summarizer" and result.get("summary"):
            with st.chat_message("assistant"):
                st.markdown(result["summary"])
            if result.get("filename"):
                st.caption(f"Saved summary to {result['filename']}")