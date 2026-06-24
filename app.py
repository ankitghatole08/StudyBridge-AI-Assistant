import time

import streamlit as st

from src.llm import load_llm
from src.utils import initialize_session
from src.utils import clear_chat

from src.rag import retrieve_context
from src.prompts import build_prompt


st.set_page_config(
    page_title="StudyBridge Assistant",
    page_icon="🎓",
    layout="wide"
)

initialize_session()

llm = load_llm()

with st.sidebar:

    st.title("🎓 StudyBridge")

    st.markdown("---")

    st.subheader("Quick Questions")

    if st.button("Application Process"):
        st.session_state.quick_question = (
            "How do I apply?"
        )

    if st.button("Student Visa"):
        st.session_state.quick_question = (
            "How do I get a student visa?"
        )

    if st.button("Dormitories"):
        st.session_state.quick_question = (
            "What dormitories are available?"
        )

    if st.button("Master Programs"):
        st.session_state.quick_question = (
            "What master's programs are offered?"
        )

    st.markdown("---")

    if st.button("Clear Chat"):
        clear_chat()
        st.rerun()

st.title("🎓 StudyBridge Assistant")

st.caption(
    "TH Bingen University Information Assistant"
)

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

question = st.chat_input(
    "Ask a question..."
)

if "quick_question" in st.session_state:

    question = st.session_state.quick_question

    del st.session_state.quick_question

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching documents..."):

            context, sources, docs = retrieve_context(
                question
            )

            prompt = build_prompt(
                context,
                question
            )

            response = llm.invoke(prompt)

            answer = response.content

        placeholder = st.empty()

        streamed = ""

        for word in answer.split():

            streamed += word + " "

            placeholder.markdown(streamed)

            time.sleep(0.01)

        st.markdown("### Sources")

        for source in sources:

            with st.expander(source):

                st.write("Retrieved document used.")

        final_message = f"""
{answer}

### Sources

{chr(10).join(f"- {s}" for s in sources)}
"""

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": final_message
        }
    )