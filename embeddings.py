import streamlit as st
from sentence_transformers import SentenceTransformer

@st.cache_resource(show_spinner="Loading embedding model...")
def get_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

def generate_embeddings(texts):
    model = get_embedding_model()
    return model.encode(texts, show_progress_bar=False)
