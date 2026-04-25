"""HTTP routes for the RAG backend."""

from fastapi import APIRouter, HTTPException, Request

from backend.rag import answer

from .schemas import ChatRequest, ChatResponse

router = APIRouter()


@router.get("/health")
def health(request: Request):
    store = request.app.state.store
    return {"status": "ok", "chunks": len(store.chunks)}


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, request: Request):
    store = request.app.state.store
    try:
        reply = answer(store, req.message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return ChatResponse(reply=reply)
