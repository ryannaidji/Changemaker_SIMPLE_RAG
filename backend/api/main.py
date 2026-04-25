"""FastAPI application entrypoint. Run from the repo root:

    uvicorn backend.api.main:app --reload
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend import config
from backend.rag import load_index

from .routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("[startup] loading index…")
    app.state.store = load_index()
    print(f"[startup] {len(app.state.store.chunks)} chunk(s) in memory")
    yield


app = FastAPI(title="RAG Changemaker", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
