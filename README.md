# SevaSetu AI

## AI-Powered Government Scheme Assistant

SevaSetu AI is a domain-specific Retrieval-Augmented Generation (RAG) system designed to simplify access to government scheme information.

The application allows users to ask natural language questions about government schemes and receive context-aware answers generated from a government scheme knowledge base.

Instead of relying only on the general knowledge of a Large Language Model, SevaSetu AI retrieves relevant information from scheme documents and provides the retrieved context to a locally running LLM.

---

## Problem Statement

Government scheme information is often distributed across multiple portals and lengthy PDF documents.

Citizens may find it difficult to quickly identify:

- Scheme eligibility criteria
- Scheme benefits
- Required documents
- Application procedures
- Relevant scheme information

General-purpose AI systems may also generate answers without grounding them in scheme-specific documents.

SevaSetu AI addresses this problem using Retrieval-Augmented Generation and semantic search.

---

## Solution

SevaSetu AI provides a conversational interface where users can ask questions related to government schemes.

The system:

1. Loads government scheme PDF documents.
2. Extracts and processes document text.
3. Divides the text into smaller chunks.
4. Generates semantic embeddings using Sentence Transformers.
5. Stores embeddings in ChromaDB.
6. Converts user questions into vector embeddings.
7. Performs semantic similarity search.
8. Retrieves relevant scheme document chunks.
9. Provides the retrieved context to Qwen 2.5 through Ollama.
10. Generates a scheme-focused response.

The system also restricts unrelated queries to maintain domain relevance.

---

## RAG Architecture

```text
Government Scheme PDFs
          |
          v
      PDF Loader
          |
          v
     Text Chunking
          |
          v
Sentence Transformer
   all-MiniLM-L6-v2
          |
          v
      Embeddings
          |
          v
       ChromaDB
          |
          v
--------------------------------
          |
      User Question
          |
          v
    Query Embedding
          |
          v
 Semantic Similarity Search
          |
          v
 Relevant Document Chunks
          |
          v
     Context Building
          |
          v
   Qwen 2.5 via Ollama
          |
          v
     Generated Answer
```

---

## Technology Stack

### Backend

- Python
- FastAPI
- Uvicorn

### AI and RAG

- Retrieval-Augmented Generation (RAG)
- Sentence Transformers
- all-MiniLM-L6-v2
- Semantic Search

### Vector Database

- ChromaDB

### Local Large Language Model

- Qwen 2.5
- Ollama

### Database and Authentication

- SQLite
- JWT Authentication
- Password Hashing

### Frontend

- HTML5
- CSS3
- JavaScript

---

## Key Features

- AI-powered government scheme assistant
- Retrieval-Augmented Generation pipeline
- Semantic search over scheme documents
- Government scheme PDF knowledge base
- Local LLM integration using Ollama
- Qwen 2.5 answer generation
- Domain-specific query restriction
- Source metadata support
- Official scheme link support
- User authentication
- JWT-based session handling
- Chat history management
- Responsive web interface

---

## Project Structure

```text
SevaSetu AI/
│
├── backend/
│   ├── api/
│   │   ├── routes.py
│   │   └── auth_routes.py
│   │
│   ├── auth/
│   │   ├── jwt_handler.py
│   │   └── password.py
│   │
│   ├── database/
│   │   ├── database.py
│   │   └── models.py
│   │
│   ├── embeddings/
│   │   └── embedding_model.py
│   │
│   ├── llm/
│   │   └── ollama_client.py
│   │
│   ├── loaders/
│   │   └── pdf_loader.py
│   │
│   ├── processing/
│   │   └── text_chunker.py
│   │
│   ├── services/
│   │   └── rag_service.py
│   │
│   ├── vectorstore/
│   │   └── chroma_store.py
│   │
│   ├── app.py
│   └── config.py
│
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── style.css
│   ├── login.css
│   ├── register.css
│   ├── dashboard.css
│   ├── script.js
│   ├── login.js
│   ├── register.js
│   └── dashboard.js
│
├── knowledge_base/
│   └── Government Scheme PDF Documents
│
├── chroma_db/
│
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
```

Move into the project directory:

```bash
cd "SevaSetu AI"
```

---

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Ollama Setup

Install Ollama and ensure the Ollama service is running.

Pull the Qwen 2.5 model:

```bash
ollama pull qwen2.5:3b
```

Verify the model:

```bash
ollama list
```

Run the model manually if required:

```bash
ollama run qwen2.5:3b
```

---

## Run the Application

From the project root directory, run:

```bash
python -m uvicorn backend.app:app --reload
```

The FastAPI server will start at:

```text
http://127.0.0.1:8000
```

Open the application in your browser.

---

## Application Workflow

```text
Landing Page
     |
     v
User Registration / Login
     |
     v
JWT Authentication
     |
     v
AI Assistant Dashboard
     |
     v
User Asks Scheme Question
     |
     v
Domain Validation
     |
     v
Semantic Retrieval
     |
     v
ChromaDB Vector Search
     |
     v
Relevant Scheme Context
     |
     v
Qwen 2.5 Local LLM
     |
     v
Generated Answer
```

---

## Example Questions

Users can ask questions such as:

```text
Who is eligible for PM Kisan?
```

```text
What are the benefits of PM Kisan?
```

```text
What documents are required for the scheme?
```

```text
How can I apply for the scheme?
```

The system is designed to remain focused on government scheme-related queries.

---

## Why Local LLM?

SevaSetu AI uses Qwen 2.5 through Ollama to run the language model locally.

Advantages include:

- No paid LLM API dependency
- No external API key required
- Local AI inference
- Better control over the AI pipeline
- Suitable for experimentation with private RAG systems

---

## Future Enhancements

- Multilingual government scheme assistance
- Voice-based interaction
- Scheme recommendation based on user eligibility
- Advanced reranking for retrieved documents
- Expanded government scheme knowledge base
- OCR-based scheme document ingestion
- Improved citation and source verification
- Mobile application support

---

## Author

**Divya Moka**

B.Tech Artificial Intelligence Engineering Student

Areas of Interest:

- Artificial Intelligence
- Data Science
- Generative AI
- Retrieval-Augmented Generation
- AI Application Development

---

## Project Purpose

SevaSetu AI was developed as an AI and Generative AI project to demonstrate the practical implementation of:

- Retrieval-Augmented Generation
- Vector Databases
- Semantic Search
- Local Large Language Models
- FastAPI Backend Development
- Full-Stack AI Application Development

---

## License

This project is developed for educational and demonstration purposes.