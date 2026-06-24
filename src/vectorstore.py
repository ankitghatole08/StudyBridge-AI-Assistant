from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

import streamlit as st


@st.cache_resource
def get_embedding_model():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


@st.cache_resource
def get_vectorstore():

    embeddings = get_embedding_model()

    return Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )