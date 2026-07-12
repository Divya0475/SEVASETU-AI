import os

import os

HF_CACHE = os.path.join(
    os.path.expanduser("~"),
    ".cache",
    "huggingface",
    "hub",
    "models--sentence-transformers--all-MiniLM-L6-v2",
    "snapshots",
    "c9745ed1d9f207416be6d2e6f8de32d1f16199bf"
)

EMBEDDING_MODEL = HF_CACHE

# ============================================================
# Base Directories
# ============================================================

# backend/
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Project Root
PROJECT_ROOT = os.path.dirname(BASE_DIR)

# knowledge_base/
KNOWLEDGE_BASE_PATH = os.path.join(PROJECT_ROOT, "knowledge_base")

# chroma_db/
CHROMA_DB_PATH = os.path.join(PROJECT_ROOT, "chroma_db")


# ============================================================
# Embedding Model Configuration
# ============================================================

import os

EMBEDDING_MODEL = os.path.join(
    os.path.expanduser("~"),
    ".cache",
    "huggingface",
    "hub",
    "models--sentence-transformers--all-MiniLM-L6-v2",
    "snapshots",
    "c9745ed1d9f207416be6d2e6f8de32d1f16199bf"
)

# ============================================================
# Ollama Configuration
# ============================================================

OLLAMA_BASE_URL = "http://localhost:11434"

OLLAMA_MODEL = "qwen2.5:3b"


# ============================================================
# Text Chunking Configuration
# ============================================================

# Number of characters per chunk
CHUNK_SIZE = 800

# Overlap between chunks
CHUNK_OVERLAP = 100


# ============================================================
# Retrieval Configuration
# ============================================================

# Number of relevant chunks to retrieve
TOP_K_RESULTS = 3


# ============================================================
# API Configuration
# ============================================================

API_TITLE = "SevaSetu AI"

API_DESCRIPTION = (
    "Government Scheme Assistant powered by "
    "FastAPI + ChromaDB + Ollama + RAG"
)

API_VERSION = "1.0.0"


# ============================================================
# Supported File Types
# ============================================================

SUPPORTED_EXTENSIONS = [
    ".pdf"
]


# ============================================================
# Utility
# ============================================================

def print_configuration():
    """
    Print project configuration.
    Useful while debugging.
    """

    print("=" * 60)
    print("SevaSetu AI Configuration")
    print("=" * 60)

    print(f"Project Root      : {PROJECT_ROOT}")
    print(f"Knowledge Base    : {KNOWLEDGE_BASE_PATH}")
    print(f"Chroma Database   : {CHROMA_DB_PATH}")

    print(f"Embedding Model   : {EMBEDDING_MODEL}")
    print(f"Ollama Model      : {OLLAMA_MODEL}")

    print(f"Chunk Size        : {CHUNK_SIZE}")
    print(f"Chunk Overlap     : {CHUNK_OVERLAP}")

    print(f"Top K Results     : {TOP_K_RESULTS}")

    print("=" * 60)


# ============================================================
# JWT Configuration
# ============================================================

JWT_SECRET_KEY = "sevasetu_ai_super_secret_key_change_this"

JWT_ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 Hours


if __name__ == "__main__":
    print_configuration()