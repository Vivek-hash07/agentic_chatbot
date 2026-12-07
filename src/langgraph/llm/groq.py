import os
import streamlit as st
from langchain_groq import ChatGroq

class Groq:
    def __init__(self, user_controls):
        self.user_controls = user_controls
        self.chat_groq = ChatGroq()

    def get_llm_model(self):
        try:
            groq_api_key = self.user_controls["Groq_api_key"]
            selected_model = self.user_controls["selected_model"]
            if groq_api_key == '' and os.environ["GROQ_API_KEY"] == '':
                st.error("Error: Groq API key is missing. Please provide a valid API key.")

            llm = ChatGroq(api_key=groq_api_key, model=selected_model)

        except KeyError as e:
            st.error(f"Error: Missing required user control: {str(e)}")
            return None

        return llm