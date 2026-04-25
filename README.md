# Project RAG Changemaker

A local RAG (Retrieval-Augmented Generation) application that answers questions from your own documents, powered by [Ollama](https://ollama.com/).

## Architecture

```
backend/        FastAPI API + RAG pipeline (ingestion, retrieval, generation)
  api/          FastAPI routes and schemas
  rag/          Ingestion, vector search, and generation logic
  config.py     Centralized configuration (environment variables)
  ingest.py     Document indexing script
documents/      Source documents to index
index/          Persistent vector index (generated)
web/            Static frontend (HTML/JS)
```

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally
- Ollama models:
  ```bash
  ollama pull nomic-embed-text
  ollama pull llama3.2
  ```

## Installation

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r backend/requirements.txt
```

## Usage

1. Place your documents (`.txt`, `.md`, ...) in `documents/`.
2. Index them:
   ```bash
   python -m backend.ingest
   ```
3. Start the API:
   ```bash
   uvicorn backend.api.main:app --reload
   ```
4. Open `web/index.html` in a browser (or serve it via a static server).

## Configuration

All options are set via environment variables (see `backend/config.py`):

| Variable | Default | Description |
|---|---|---|
| `RAG_EMBED_MODEL` | `nomic-embed-text` | Ollama embedding model |
| `RAG_CHAT_MODEL` | `llama3.2` | Ollama generation model |
| `RAG_TOP_K` | `3` | Number of retrieved chunks |
| `RAG_CHUNK_MAX_CHARS` | `800` | Max chunk size |
| `RAG_API_HOST` | `0.0.0.0` | API host |
| `RAG_API_PORT` | `8000` | API port |
| `RAG_CORS_ORIGINS` | `*` | Allowed CORS origins |
