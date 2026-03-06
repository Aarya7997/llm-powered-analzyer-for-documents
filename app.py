import streamlit as st
import numpy as np

from document_loader import load_pdf
from text_chunker import chunk_text
from embeddings import generate_embeddings
from vector_store import create_faiss_index, search_index
from qa_engine import answer_question

st.set_page_config(page_title="LLM Document Analyzer", layout="wide")
st.title("📄 LLM-Powered Document Analyzer")

uploaded_file = st.file_uploader("Upload a PDF document", type="pdf")

if uploaded_file:
    if "ready" not in st.session_state:
        if st.button("Process Document"):
            with st.spinner("Reading document..."):
                text = load_pdf(uploaded_file)

            with st.spinner("Chunking text..."):
                chunks = chunk_text(text)

            with st.spinner("Generating embeddings (first time is slow)..."):
                embeddings = generate_embeddings(chunks)

            with st.spinner("Building vector index..."):
                index = create_faiss_index(embeddings)

            st.session_state.chunks = chunks
            st.session_state.index = index
            st.session_state.ready = True

            st.success("Document processed successfully!")

if "ready" in st.session_state:
    question = st.text_input("Ask a question about the document")

    if question:
        query_embedding = generate_embeddings([question])
        top_indices = search_index(
            st.session_state.index,
            np.array(query_embedding)
        )

        context = "\n".join(
            [st.session_state.chunks[i] for i in top_indices]
        )

        answer = answer_question(context, question)

        st.subheader("Answer")
        st.write(answer)
