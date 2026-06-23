import streamlit as st

from src.llm import load_llm
from src.utils import initialize_session

from src.rag import retrieve_context
from src.prompts import build_prompt


st.set_page_config(
    page_title="StudyBridge Assistant",
    page_icon="🎓",
    layout="wide"
)

initialize_session()

llm = load_llm()

st.title("🎓 StudyBridge Assistant")

st.caption("TH Bingen Student Assistant")

with st.sidebar:

    st.header("Quick Questions")

    st.write("• Application Process")

    st.write("• Tuition Fees")

    st.write("• Dormitories")

    st.write("• Visa Information")

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

question = st.chat_input(
    "Ask a question about TH Bingen"
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    with st.spinner("Searching documents..."):

        context, sources = retrieve_context(
            question
        )

        prompt = build_prompt(
            context,
            question
        )

        response = llm.invoke(
            prompt
        )

        answer = response.content

        source_text = "\n".join(
            [f"- {s}" for s in sources]
        )

        final_answer = f"""
{answer}

### Sources

{source_text}
"""

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": final_answer
        }
    )

    with st.chat_message("assistant"):

        st.markdown(final_answer)