"""RAG pipeline: ingestion → retrieval → generation."""

from .ingestion import Store, build_index, load_index
from .retrieval import retrieve
from .generation import answer

__all__ = ["Store", "build_index", "load_index", "retrieve", "answer"]
