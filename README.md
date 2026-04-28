# PDF Insight: RAG-Powered Document Assistant

A high-performance Retrieval-Augmented Generation (RAG) system designed to let you query your PDF documents with natural language. This project explores the intersection of local-first data processing and state-of-the-art open-source LLMs.

## Overview
PDF Insight provides a seamless interface to upload, index, and chat with your documents. Unlike generic chatbots, this system uses a specialized RAG pipeline to ensure that answers are grounded in your specific data, significantly reducing hallucinations.

### Why this project?
- **Data Privacy:** Uses local embeddings to ensure your document vectors stay on your machine.
- **Accuracy:** Implements a refined retrieval strategy to find the most relevant context.
- **Performance:** Optimized for low-latency responses using the Qwen2.5-7B-Instruct model via the HuggingFace Inference API.

## Technical Pipeline
The system is built on a robust RAG stack:

- **Text Processing:** `RecursiveCharacterTextSplitter` with a chunk size of 1000 and an overlap of 200 to maintain context across chunks.
- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2` via HuggingFace (Local).
- **Vector Store:** `ChromaDB` for persistent, high-speed semantic search.
- **LLM:** `Qwen2.5-7B-Instruct` for context-aware answer generation.
- **Backend:** FastAPI for asynchronous request handling.
- **Frontend:** Streamlit for a responsive, interactive UI.

---

## Getting Started

### 1. Installation
Clone the repository and install the required dependencies:

```bash
git clone <your-repo-url>
cd My-RAG-PROJECT
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configuration
Create a `.env` file in the root directory and add your HuggingFace API token:

```env
HF_API_TOKEN=your_huggingface_token_here
```

### 3. Running the App
The project includes a convenience script to launch both the backend and frontend services simultaneously:

```powershell
./run.bat
```

- **Backend (FastAPI):** http://localhost:8000
- **Frontend (Streamlit):** http://localhost:8501

---

## Project Architecture
```text
My-RAG-PROJECT/
├── backend/
│   ├── main.py              # FastAPI server & API routes
│   ├── rag_pipeline.py      # Core RAG logic & LLM integration
│   └── document_processor.py # PDF parsing & chunking logic
├── frontend/
│   └── app.py               # Streamlit user interface
├── chroma_db/               # Local persistent vector database
├── requirements.txt         # Dependency manifest
└── run.bat                  # Service launcher
```

---

## Roadmap
- [ ] **Chat History:** Add memory to the RAG pipeline for multi-turn conversations.
- [ ] **Multi-Document Support:** Allow querying across multiple PDFs simultaneously.
- [ ] **Source Citations:** Display exactly which page/chunk the answer was pulled from.
- [ ] **Local LLM:** Option to run the LLM fully locally via Ollama or Llama.cpp.

---

## Acknowledgements
Built using the [LangChain](https://www.langchain.com/) framework and powered by the open-source [Qwen2.5](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) model.
