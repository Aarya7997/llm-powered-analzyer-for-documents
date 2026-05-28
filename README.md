LLM-Powered Document Analyzer with Semantic Search
A Retrieval-Augmented Generation (RAG) app to upload PDF/text documents and ask questions about them in plain English. Answers are generated from retrieved document context, keeping responses grounded and reducing hallucination.
Built with Python, FAISS, and Streamlit.


Architecture
#mermaid-rkk-r2{font-family:"Anthropic Sans",system-ui,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:16px;fill:#E5E5E5;}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#mermaid-rkk-r2 .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#mermaid-rkk-r2 .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#mermaid-rkk-r2 .error-icon{fill:#CC785C;}#mermaid-rkk-r2 .error-text{fill:#3387a3;stroke:#3387a3;}#mermaid-rkk-r2 .edge-thickness-normal{stroke-width:1px;}#mermaid-rkk-r2 .edge-thickness-thick{stroke-width:3.5px;}#mermaid-rkk-r2 .edge-pattern-solid{stroke-dasharray:0;}#mermaid-rkk-r2 .edge-thickness-invisible{stroke-width:0;fill:none;}#mermaid-rkk-r2 .edge-pattern-dashed{stroke-dasharray:3;}#mermaid-rkk-r2 .edge-pattern-dotted{stroke-dasharray:2;}#mermaid-rkk-r2 .marker{fill:#A1A1A1;stroke:#A1A1A1;}#mermaid-rkk-r2 .marker.cross{stroke:#A1A1A1;}#mermaid-rkk-r2 svg{font-family:"Anthropic Sans",system-ui,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:16px;}#mermaid-rkk-r2 p{margin:0;}#mermaid-rkk-r2 .label{font-family:"Anthropic Sans",system-ui,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#E5E5E5;}#mermaid-rkk-r2 .cluster-label text{fill:#3387a3;}#mermaid-rkk-r2 .cluster-label span{color:#3387a3;}#mermaid-rkk-r2 .cluster-label span p{background-color:transparent;}#mermaid-rkk-r2 .label text,#mermaid-rkk-r2 span{fill:#E5E5E5;color:#E5E5E5;}#mermaid-rkk-r2 .node rect,#mermaid-rkk-r2 .node circle,#mermaid-rkk-r2 .node ellipse,#mermaid-rkk-r2 .node polygon,#mermaid-rkk-r2 .node path{fill:transparent;stroke:#A1A1A1;stroke-width:1px;}#mermaid-rkk-r2 .rough-node .label text,#mermaid-rkk-r2 .node .label text,#mermaid-rkk-r2 .image-shape .label,#mermaid-rkk-r2 .icon-shape .label{text-anchor:middle;}#mermaid-rkk-r2 .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#mermaid-rkk-r2 .rough-node .label,#mermaid-rkk-r2 .node .label,#mermaid-rkk-r2 .image-shape .label,#mermaid-rkk-r2 .icon-shape .label{text-align:center;}#mermaid-rkk-r2 .node.clickable{cursor:pointer;}#mermaid-rkk-r2 .root .anchor path{fill:#A1A1A1!important;stroke-width:0;stroke:#A1A1A1;}#mermaid-rkk-r2 .arrowheadPath{fill:#0b0b0b;}#mermaid-rkk-r2 .edgePath .path{stroke:#A1A1A1;stroke-width:1px;}#mermaid-rkk-r2 .flowchart-link{stroke:#A1A1A1;fill:none;}#mermaid-rkk-r2 .edgeLabel{background-color:transparent;text-align:center;}#mermaid-rkk-r2 .edgeLabel p{background-color:transparent;}#mermaid-rkk-r2 .edgeLabel rect{opacity:0.5;background-color:transparent;fill:transparent;}#mermaid-rkk-r2 .labelBkg{background-color:rgba(0, 0, 0, 0.5);}#mermaid-rkk-r2 .cluster rect{fill:#CC785C;stroke:hsl(15, 12.3364485981%, 48.0392156863%);stroke-width:1px;}#mermaid-rkk-r2 .cluster text{fill:#3387a3;}#mermaid-rkk-r2 .cluster span{color:#3387a3;}#mermaid-rkk-r2 div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"Anthropic Sans",system-ui,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:12px;background:#CC785C;border:1px solid hsl(15, 12.3364485981%, 48.0392156863%);border-radius:2px;pointer-events:none;z-index:100;}#mermaid-rkk-r2 .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#E5E5E5;}#mermaid-rkk-r2 rect.text{fill:none;stroke-width:0;}#mermaid-rkk-r2 .icon-shape,#mermaid-rkk-r2 .image-shape{background-color:transparent;text-align:center;}#mermaid-rkk-r2 .icon-shape p,#mermaid-rkk-r2 .image-shape p{background-color:transparent;padding:2px;}#mermaid-rkk-r2 .icon-shape .label rect,#mermaid-rkk-r2 .image-shape .label rect{opacity:0.5;background-color:transparent;fill:transparent;}#mermaid-rkk-r2 .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#mermaid-rkk-r2 .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#mermaid-rkk-r2 .node .neo-node{stroke:#A1A1A1;}#mermaid-rkk-r2 [data-look="neo"].node rect,#mermaid-rkk-r2 [data-look="neo"].cluster rect,#mermaid-rkk-r2 [data-look="neo"].node polygon{stroke:url(#mermaid-rkk-r2-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#mermaid-rkk-r2 [data-look="neo"].node path{stroke:url(#mermaid-rkk-r2-gradient);stroke-width:1px;}#mermaid-rkk-r2 [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#mermaid-rkk-r2 [data-look="neo"].node .neo-line path{stroke:#A1A1A1;filter:none;}#mermaid-rkk-r2 [data-look="neo"].node circle{stroke:url(#mermaid-rkk-r2-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#mermaid-rkk-r2 [data-look="neo"].node circle .state-start{fill:#000000;}#mermaid-rkk-r2 [data-look="neo"].icon-shape .icon{fill:url(#mermaid-rkk-r2-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#mermaid-rkk-r2 [data-look="neo"].icon-shape .icon-neo path{stroke:url(#mermaid-rkk-r2-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#mermaid-rkk-r2 :root{--mermaid-font-family:"Anthropic Sans",system-ui,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;}Upload PDF / TXTChunk textGenerate embeddingsFAISS indexUser questionEmbed queryRetrieve top-k chunksLLM generates answer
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
