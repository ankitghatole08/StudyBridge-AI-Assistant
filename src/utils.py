import streamlit as st
import json


def initialize_session():

    if "messages" not in st.session_state:

        st.session_state.messages = []


def clear_chat():

    st.session_state.messages = []


def export_chat():

    return json.dumps(
        st.session_state.messages,
        indent=2
    )