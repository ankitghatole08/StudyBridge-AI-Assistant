import streamlit as st

from src.llm import load_llm
from src.utils import initialize_session

st.set_page_config(
    page_title="StudyBridge Assistant",
    page_icon="🎓",
    layout="wide"
)

initialize_session()

llm = load_llm()

st.title("🎓 StudyBridge Assistant")

st.caption("TH Bingen Student Assistant")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask a question")

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    response = llm.invoke(question)

    answer = response.content

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):
        st.markdown(answer)