import streamlit as st
import os

from src.langgraph.UI.ui_config import Config

class LoadStreamltiUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_ui(self):
        st.set_page_config(page_title=self.config.get_page_title())
        st.title(self.config.get_page_title())

        with st.sidebar:
            llm_option = self.config.get_llm_options()
            usecase_option = self.config.get_usecase_options()

            #LLM selection
            self.user_controls["selected_llm"] = st.selectbox("Select LLM", llm_option)

            if self.user_controls["selected_llm"] == "Groq":
                model_option = self.config.get_groq_model()
                self.user_controls["selected_model"] = st.selectbox("Select Model", [model_option])
                self.user_controls["Groq_api_key"] = st.session_state["Groq_api_key"] = st.text_input("API Key", type="password")

                if not self.user_controls["Groq_api_key"]:
                    st.warning("Please enter your Groq API key to proceed. Don't have one? Get it from https://groq.com/")

            #Usecase selection
            self.user_controls["selected_usecase"] = st.selectbox("Select Usecase", usecase_option)
            if self.user_controls["selected_usecase"] in {"Chatbot with tools", "AI News Summarizer"}:
                tavily_api_key = st.text_input("Tavily API Key", type="password")
                os.environ["TAVILY_API_KEY"] = tavily_api_key
                self.user_controls["TAVILY_API_KEY"] = tavily_api_key

                if not tavily_api_key:
                    st.warning("Please enter your Tavily API key to proceed.")

            if self.user_controls["selected_usecase"] == "AI News Summarizer":
                st.header("AI News Summarizer")
                timeframe = st.selectbox(
                    "Select Timeframe",
                    ["Daily", "Weekly", "Monthly"],
                    index=0,
                )
                self.user_controls["selected_timeframe"] = timeframe.casefold()
                self.user_controls["fetch_news"] = st.button(
                    "Fetch Latest AI News",
                    use_container_width=True,
                )

        return self.user_controls