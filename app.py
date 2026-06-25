import time

from src.memory import save_chat

import streamlit as st

from src.intent import classify_intent

from src.catalog import (
    get_masters,
    get_special_programs,
    get_english_programs,
    get_programs_by_ects
)

from src.llm import load_llm
from src.memory import get_chat_history

from src.utils import (
    initialize_session,
    clear_chat,
    export_chat
)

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

    st.subheader("Quick Actions")

    with st.expander(
        "🎓 Programs",
        expanded=True
    ):

        if st.button(
            "Master Programs"
        ):
            st.session_state.quick_question = (
                "What master's programs are available?"
            )

        if st.button(
            "English Programs"
        ):
            st.session_state.quick_question = (
                "Which programs are taught in English?"
            )

    with st.expander(
        "🛂 Student Visa"
    ):

        if st.button(
            "Visa Guide"
        ):
            st.session_state.quick_question = (
                "How do I get a student visa?"
            )

    with st.expander(
        "🏠 Accommodation"
    ):

        if st.button(
            "Dormitories"
        ):
            st.session_state.quick_question = (
                "What dormitories are available?"
            )

    with st.expander(
        "📝 Admission"
    ):

        if st.button(
            "Application Process"
        ):
            st.session_state.quick_question = (
                "How do I apply?"
            )

    st.markdown("---")

    if st.button(
        "Clear Chat"
    ):
        clear_chat()
        st.rerun()

    st.download_button(
        label="Export Chat",
        data=export_chat(),
        file_name="studybridge_chat.json",
        mime="application/json"
    )

st.title(
    "🎓 StudyBridge Assistant"
)

st.caption(
    "TH Bingen University Information Assistant"
)

for msg in st.session_state.messages:

    with st.chat_message(
        msg["role"]
    ):

        st.markdown(
            msg["content"]
        )

question = st.chat_input(
    "Ask a question..."
)

if "quick_question" in st.session_state:

    question = (
        st.session_state.quick_question
    )

    del st.session_state.quick_question

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    save_chat(
        st.session_state.messages
    )

    with st.chat_message(
        "user"
    ):
        st.markdown(question)

    normalized = question.lower()

    intent = classify_intent(
        question
    )

    # ==================================
    # MASTER PROGRAMS
    # ==================================

    if intent == "catalog":

        programs = get_masters()

        answer = (
            "### Available Master's Programs\n\n"
        )

        for p in programs:

            answer += (
                f"- {p['program_name']}\n"
            )

        with st.chat_message(
            "assistant"
        ):
            st.markdown(answer)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        save_chat(
            st.session_state.messages
        )

        st.stop()

    # ==================================
    # ENGLISH PROGRAMS
    # ==================================

    if intent == "english_programs":

        programs = (
            get_english_programs()
        )

        answer = (
            "### English-Taught Programs\n\n"
        )

        if not programs:

            answer += (
                "No English-taught programs found."
            )

        else:

            for p in programs:

                answer += (
                    f"- {p['program_name']}"
                )

                if p.get(
                    "duration"
                ):

                    answer += (
                        f" ({p['duration']})"
                    )

                answer += "\n"

        with st.chat_message(
            "assistant"
        ):
            st.markdown(answer)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        save_chat(
            st.session_state.messages
        )

        st.stop()

    # ==================================
    # ECTS SEARCH
    # ==================================

    if intent == "ects":

        programs = (
            get_programs_by_ects(
                90
            )
        )

        answer = (
            "### Programs with 90 ECTS\n\n"
        )

        if not programs:

            answer += (
                "No programs found."
            )

        else:

            for p in programs:

                answer += (
                    f"- {p['program_name']}\n"
                )

        with st.chat_message(
            "assistant"
        ):
            st.markdown(answer)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        save_chat(
            st.session_state.messages
        )

        st.stop()

    # ==================================
    # COMPUTER SCIENCE PROGRAM
    # ==================================

    if (
        "computer science"
        in normalized
        or "informatics"
        in normalized
    ):

        programs = (
            get_special_programs()
        )

        answer = ""

        for p in programs:

            if (
                "computer science"
                in p[
                    "program_name"
                ].lower()
            ):

                answer = f"""
### {p['program_name']}

- Degree: {p.get('degree', 'N/A')}
- Language: {p.get('language', 'N/A')}
- Duration: {p.get('duration', 'N/A')}
- ECTS: {p.get('ects', 'N/A')}
- Tuition: {p.get('tuition', 'N/A')}
- Semester Fee: {p.get('semester_fee', 'N/A')}
"""

                break

        if answer:

            with st.chat_message(
                "assistant"
            ):
                st.markdown(answer)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            save_chat(
                st.session_state.messages
            )

            st.stop()

    # ==================================
    # RAG ROUTE
    # ==================================

    with st.chat_message(
        "assistant"
    ):

        with st.spinner(
            "Searching documents..."
        ):

            context, sources, docs = (
                retrieve_context(
                    question
                )
            )

            if not context.strip():

                answer = (
                    "I couldn't find that information "
                    "in the university documents."
                )

                sources = []

            else:

                history = (
                    get_chat_history(
                        st.session_state.messages
                    )
                )

                prompt = build_prompt(
                    context,
                    question,
                    history
                )

                response = (
                    llm.invoke(
                        prompt
                    )
                )

                answer = (
                    response.content
                )

        placeholder = st.empty()

        streamed = ""

        for word in answer.split():

            streamed += (
                word + " "
            )

            placeholder.markdown(
                streamed
            )

            time.sleep(0.01)

        if sources:

            st.markdown(
                "### Sources"
            )

            for source in sources:

                with st.expander(
                    source["source"]
                ):

                    st.caption(
                        f"Chunk ID: {source['chunk_id']}"
                    )

                    st.write(
                        source["preview"]
                    )

        source_names = []

        for s in sources:

            if isinstance(
                s,
                dict
            ):

                source_names.append(
                    s["source"]
                )

        suggestions = """

### Suggested Questions

- What are the admission requirements?
- Which programs are taught in English?
- What dormitories are available?
- How do I apply?
"""

        final_message = f"""
{answer}

{suggestions}

### Sources

{chr(10).join(f"- {s}" for s in source_names)}
"""

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": final_message
        }
    )

    save_chat(
        st.session_state.messages
    )