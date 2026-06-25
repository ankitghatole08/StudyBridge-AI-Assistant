import json

import streamlit as st

from src.memory import (
    load_chat,
    save_chat
)


def initialize_session():

    if (
        "messages"
        not in st.session_state
    ):

        st.session_state.messages = (
            load_chat()
        )


def clear_chat():

    st.session_state.messages = []

    save_chat([])


def export_chat():

    return json.dumps(
        st.session_state.messages,
        indent=4
    )