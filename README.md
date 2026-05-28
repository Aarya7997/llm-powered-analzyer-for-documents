LLM-Powered Document Analyzer with Semantic Search
A Retrieval-Augmented Generation (RAG) app to upload PDF/text documents and ask questions about them in plain English. Answers are generated from retrieved document context, keeping responses grounded and reducing hallucination.
Built with Python, FAISS, and Streamlit.

Pipeline:

Parse and chunk the uploaded document.
Embed chunks and store them in a FAISS index.
Embed the question and retrieve the most similar chunks.
Pass retrieved chunks to the LLM to generate a grounded answer.

Tech Stack

Python
Streamlit (UI)
FAISS (vector search)
Embeddings: <e.g. sentence-transformers / OpenAI>
LLM: <e.g. OpenAI / Hugging Face model>
PDF parsing: <e.g. pypdf>

Setup
bashgit clone https://github.com/Aarya7997/llm-powered-analzyer-for-documents.git
cd llm-powered-analzyer-for-documents

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
If using a hosted model, set the API key:
bashexport <YOUR_API_KEY_VAR>="your-key-here"
Run
bashstreamlit run app.py

Usage

Upload a PDF or text file.
Wait for indexing to finish.
Ask a question and read the answer.
