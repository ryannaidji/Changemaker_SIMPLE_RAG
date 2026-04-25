"""CLI: (re)build the vector index from the documents/ folder.

Run from the repo root:

    python -m backend.ingest
"""

from backend.rag import build_index

if __name__ == "__main__":
    build_index()
