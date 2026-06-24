import streamlit as st


def initialize_session():

    if "messages" not in st.session_state:

        st.session_state.messages = []


def clear_chat():

    st.session_state.messages = []