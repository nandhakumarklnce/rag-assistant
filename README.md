# AI-Powered Document RAG Assistant

An AI-powered **Retrieval-Augmented Generation (RAG)** application that allows users to ask questions about PDF documents and receive context-based answers.

The system extracts information from documents, converts the content into vector embeddings, retrieves relevant sections using semantic search, and generates answers using Google's Gemini API.

This project currently uses a fictional Swiggy Restaurant Partner Handbook as its sample document. The RAG architecture is designed to support other PDF documents as well.

## Project Overview

Large Language Models can sometimes generate incorrect information when answering questions about specific documents.

This project implements Retrieval-Augmented Generation (RAG) to improve answer relevance and reduce hallucinations by retrieving information from the uploaded document before generating a response.

### How It Works

1. Extract text from PDF documents using PyMuPDF.
2. Split extracted text into smaller chunks using custom Python logic.
3. Generate vector embeddings using Sentence Transformers.
4. Store document chunks and embeddings in ChromaDB.
5. Convert the user's question into an embedding.
6. Retrieve the most relevant chunks using cosine similarity.
7. Pass the retrieved context to the Gemini API.
8. Generate an answer based on the retrieved document content.
9. Display the response through an interactive Streamlit interface.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database |
| Google Gemini API | Answer generation |
| FastAPI | Backend API |
| Streamlit | Frontend interface |

## Project Structure

```text
document-rag-assistant/
│
├── app/
│   ├── main.py
│   └── streamlit_app.py
│
├── data/
│   ├── Swiggy_Restaurant_Partner_Handbook.pdf
│   └── extracted_text.txt
│
├── ingestion/
│   ├── pdf_loader.py
│   ├── chunking.py
│   └── embedding.py
│
├── vectorstore/
│   └── chroma_store.py
│
├── rag/
│   └── retrieval.py
│
├── llm/
│   └── gemini_client.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nandhakumarklnce/rag-assistant.git
cd rag-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

### 5. Build the vector database

```bash
python -m vectorstore.chroma_store
```

This processes the sample PDF, creates text chunks, generates embeddings, and stores them in ChromaDB.

### 6. Start the FastAPI backend

```bash
python -m uvicorn app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 7. Start the Streamlit frontend

Open another terminal:

```bash
python -m streamlit run app/streamlit_app.py
```

Open the application:

http://localhost:8501

## Key Features

- PDF document text extraction
- Custom text chunking with overlap
- Semantic search using vector embeddings
- Persistent vector storage with ChromaDB
- Context-based answer generation using Gemini
- FastAPI backend integration
- Interactive Streamlit chat interface
- Source page references

## Example Use Cases

The system can be adapted to answer questions from different types of documents:

- Company handbooks
- Technical documentation
- Research papers
- Business reports
- Educational materials
- Policy documents

## Future Improvements

- Support multiple PDF documents.
- Add document upload functionality through the UI.
- Improve retrieval accuracy with advanced chunking.
- Add similarity threshold filtering.
- Implement conversation memory.
- Deploy the application online.

## Author

**Nandha Kumar**

B.Tech – Artificial Intelligence and Data Science

GitHub: [nandhakumarklnce](https://github.com/nandhakumarklnce)

---

*This project demonstrates the practical implementation of Retrieval-Augmented Generation using vector databases, embeddings, LLM integration, and API development.*
