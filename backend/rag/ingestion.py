"""Ingestion stage: load documents, chunk, embed, persist the vector store."""

from __future__ import annotations

import pickle
from dataclasses import dataclass

import numpy as np
import ollama

from backend import config


@dataclass
class Store:
    """In-memory vector store: parallel lists of chunks and L2-normalized embeddings."""

    chunks: list[str]
    embeddings: np.ndarray  # shape (n, dim)


def chunk_text(text: str, max_chars: int = config.CHUNK_MAX_CHARS) -> list[str]:
    """Split text into chunks by paragraph, merging small ones up to max_chars."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks: list[str] = []
    buf = ""
    for p in paragraphs:
        if len(buf) + len(p) + 2 <= max_chars:
            buf = f"{buf}\n\n{p}" if buf else p
        else:
            if buf:
                chunks.append(buf)
            if len(p) <= max_chars:
                buf = p
            else:
                for i in range(0, len(p), max_chars):
                    chunks.append(p[i : i + max_chars])
                buf = ""
    if buf:
        chunks.append(buf)
    return chunks


def embed(texts: list[str]) -> np.ndarray:
    """Embed a list of texts with Ollama; returns L2-normalized float32 matrix."""
    vectors = []
    for t in texts:
        resp = ollama.embeddings(model=config.EMBED_MODEL, prompt=t)
        vectors.append(resp["embedding"])
    arr = np.asarray(vectors, dtype=np.float32)
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return arr / norms


def build_index() -> Store:
    """Read every .txt/.md file in documents/, chunk, embed, and persist."""
    if not config.DOCS_DIR.exists():
        raise FileNotFoundError(f"Documents folder not found: {config.DOCS_DIR}")

    files = sorted(
        p for p in config.DOCS_DIR.iterdir() if p.suffix.lower() in {".txt", ".md"}
    )
    if not files:
        raise RuntimeError(f"No documents found in {config.DOCS_DIR}")

    all_chunks: list[str] = []
    for f in files:
        text = f.read_text(encoding="utf-8")
        for c in chunk_text(text):
            all_chunks.append(f"[{f.name}]\n{c}")

    print(f"[ingest] {len(files)} file(s), {len(all_chunks)} chunk(s)")
    embeddings = embed(all_chunks)
    store = Store(chunks=all_chunks, embeddings=embeddings)

    config.INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    with config.INDEX_PATH.open("wb") as fh:
        pickle.dump(store, fh)
    print(f"[ingest] index saved to {config.INDEX_PATH}")
    return store


def load_index() -> Store:
    """Load the persisted index, or build it from documents/ if missing."""
    if not config.INDEX_PATH.exists():
        return build_index()
    with config.INDEX_PATH.open("rb") as fh:
        return pickle.load(fh)
