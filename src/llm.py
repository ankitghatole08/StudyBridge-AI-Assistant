from langchain_ollama import ChatOllama
import streamlit as st


@st.cache_resource
def load_llm():

    return ChatOllama(
        model="qwen2.5:1.5b",
        temperature=0.1
    )