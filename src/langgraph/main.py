from src.langgraph.llm.groq import Groq
import streamlit as st
from src.langgraph.UI.streamlit.loadUI import LoadStreamltiUI
from src.langgraph.graph.graphBuilder import GraphBuilder
from src.langgraph.UI.streamlit.display_result import DisplayResultSteamlit

def load_langgraph_agenticai_app():
    """Load the LangGraph Agentic AI application.
    This function initializes the Streamlit UI, Handles User Inputs, Configures the LLM model,
    sets up the graph based on the selected use cases, and display the output while implementing exception handling for robustness.
    """

    #load ui
    ui_loader = LoadStreamltiUI()
    user_inputs = ui_loader.load_ui()

    if not user_inputs:
        st.error("Error: Faild to load user input from the UI")
        return 

    user_message = st.chat_input("Type your message here...")

    if user_message:
        try:
            #configure LLM
            obj_llm_config = Groq(user_controls=user_inputs)
            model = obj_llm_config.get_llm_model()

            if not model:
                st.error("Error: Failed to configure the LLM model. Please check your API key and model selection.")
                return

            # Initialize the graph based on the selected use case
            usecase = user_inputs.get("selected_usecase")
            if not usecase:
                st.error("Error: No use case selected. Please select a use case from the sidebar.")
                return

            # graph builder
            graph_builder = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                DisplayResultSteamlit(usecase, graph, user_message).display_result_on_ui()
            except ValueError as ve:
                st.error(f"Error: {str(ve)}")
                return   
        except Exception as e:
            st.error(f"An unexpected error occurred: {str(e)}")
