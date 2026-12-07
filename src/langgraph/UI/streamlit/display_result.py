import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage

class DisplayResultSteamlit:
    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message

    def display_result_on_ui(self):
        usecase = self.usecase.strip().casefold().replace(" ", "_")
        if usecase not in {"basic_chatbot", "chatbot_with_tools"}:
            raise ValueError(f"Unsupported use case: {self.usecase}")

        result = self.graph.invoke(
            {"messages": [("user", self.user_message)]}
        )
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