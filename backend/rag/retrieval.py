"""Retrieval stage: given a query, pull the top-k most relevant chunks."""

from __future__ import annotations

import numpy as np

from backend import config

from .ingestion import Store, embed


def retrieve(store: Store, query: str, k: int = config.TOP_K) -> list[str]:
    """Return the k chunks whose embeddings are closest to the query."""
    q = embed([query])[0]
    scores = store.embeddings @ q
    top = np.argsort(-scores)[:k]
    return [store.chunks[i] for i in top]
