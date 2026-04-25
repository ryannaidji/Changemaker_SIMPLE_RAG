"""Centralized configuration for the RAG backend.

All tunables live here. Override any value at runtime via env vars.
"""

from __future__ import annotations

import os
from pathlib import Path

# ---------- Paths ----------
BASE_DIR = Path(__file__).resolve().parent.parent  # project root
DOCS_DIR = BASE_DIR / "documents"
INDEX_DIR = BASE_DIR / "index"
INDEX_PATH = INDEX_DIR / "store.pkl"

# ---------- Models (Ollama) ----------
EMBED_MODEL = os.getenv("RAG_EMBED_MODEL", "nomic-embed-text")
CHAT_MODEL = os.getenv("RAG_CHAT_MODEL", "llama3.2")

# ---------- Retrieval ----------
TOP_K = int(os.getenv("RAG_TOP_K", "3"))
CHUNK_MAX_CHARS = int(os.getenv("RAG_CHUNK_MAX_CHARS", "800"))

# ---------- API ----------
API_HOST = os.getenv("RAG_API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("RAG_API_PORT", "8000"))
CORS_ORIGINS = os.getenv("RAG_CORS_ORIGINS", "*").split(",")

# ---------- Prompt ----------
SYSTEM_PROMPT = (
    "You are an assistant that answers questions using only the provided "
    "context. If the answer is not in the context, say so honestly. "
    "Answer clearly and concisely."
)
