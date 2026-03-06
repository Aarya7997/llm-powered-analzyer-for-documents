import faiss
import numpy as np
import streamlit as st

@st.cache_resource
def create_faiss_index(embeddings):
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))
    return index

def search_index(index, query_embedding, top_k=3):
    _, indices = index.search(query_embedding, top_k)
    return indices[0]
