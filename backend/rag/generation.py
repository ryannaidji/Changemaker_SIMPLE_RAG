"""Generation stage: run retrieval, then ask the LLM for an answer."""

from __future__ import annotations

import ollama

from backend import config

from .ingestion import Store
from .retrieval import retrieve


def answer(store: Store, question: str) -> str:
    """Retrieve context, format prompt, call the chat model, return the reply."""
    context_chunks = retrieve(store, question)
    context = "\n\n---\n\n".join(context_chunks)
    user_content = f"Context:\n{context}\n\nQuestion: {question}"

    resp = ollama.chat(
        model=config.CHAT_MODEL,
        messages=[
            {"role": "system", "content": config.SYSTEM_PROMPT},
            {"role": "user", "content": user_content},
        ],
    )
    return resp["message"]["content"].strip()
