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
            if self.user_controls["selected_usecase"] == "Chatbot with tools":
                os.environ["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"] = st.session_state["TAVILY_API_KEY"] = st.text_input("Travily API Key", type="password")

                if not self.user_controls["TAVILY_API_KEY"]:
                    st.warning("Please enter your Travily API key to proceed. Don't have one? Get it from https://travily.com/")

        return self.user_controls