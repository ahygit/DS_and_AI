import os
import uuid
from typing import List, Dict, Any
from fastapi import FastAPI, Body
from fastapi.responses import RedirectResponse, HTMLResponse
from pydantic import BaseModel
from dotenv import load_dotenv

from qdrant_client import QdrantClient
from qdrant_client.http.models import Filter, SearchRequest, PointStruct, VectorParams, Distance, FieldCondition, MatchValue

#from sentence_transformers import SentenceTransformer
from openai import OpenAI

load_dotenv()

app = FastAPI(title="LLMOps Lab API", version="0.1.0")

# Env
QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
COLLECTION = os.getenv("QDRANT_COLLECTION", "docs")
#EMBED_MODEL_NAME = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
EMBED_MODEL_NAME = "nomic-embed-text"
TOP_K = int(os.getenv("TOP_K", "4"))

OLLAMA_BASE = os.getenv("OLLAMA_OPENAI_BASE_URL", "http://localhost:11434/v1")
OLLAMA_KEY = os.getenv("OLLAMA_API_KEY", "ollama")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:1b-instruct-q4_0")

# Clients
qdrant = QdrantClient(url=QDRANT_URL)
#embedder = SentenceTransformer(EMBED_MODEL_NAME)


openai_client = OpenAI(base_url=OLLAMA_BASE, api_key=OLLAMA_KEY)

#def embed(texts: List[str]):
#    return embedder.encode(texts, normalize_embeddings=True).tolist()

def embed(texts: list[str]):
    resp = openai_client.embeddings.create(model=EMBED_MODEL_NAME, input=texts)
    return [d.embedding for d in resp.data]

@app.get("/",include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

@app.get("/ui", response_class=HTMLResponse, include_in_schema=False)
def ui():
    """Serve the interactive testing UI"""
    try:
        with open("test_ui.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>UI file not found</h1><p>Make sure test_ui.html is in the project root directory.</p>")

@app.get("/health")
def health():
    return {"ok": True}

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
def chat(req: ChatRequest):
    # 1) Embed query
    q_vec = embed([req.question])[0]

    # 2) Search Qdrant
    results = qdrant.search(
        collection_name=COLLECTION,
        query_vector=q_vec,
        limit=TOP_K
    )

    # 3) Build context + citations
    contexts = []
    citations = []
    for r in results:
        payload = r.payload or {}
        text = payload.get("text", "")
        doc_id = payload.get("doc_id", "unknown")
        contexts.append(text)
        citations.append({"doc_id": doc_id, "score": r.score})

    context_block = "\n\n---\n".join(contexts) if contexts else "No context found."

    # 4) Call Ollama (OpenAI-compatible)
    prompt = f"You are a helpful RAG assistant. Use the context to answer.\n\nContext:\n{context_block}\n\nQuestion: {req.question}\nAnswer with citations as [doc_id]."
    resp = openai_client.chat.completions.create(
        model=OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=128,                     # reduced token limit
        extra_body={
            "options": {
                "num_thread": 2,            # reduce threads
                "num_ctx": 512,             # smaller context
                "num_batch": 32,            # smaller batch
                "keep_alive": "5m"          # shorter keep alive
            }
        }
    )

    answer = resp.choices[0].message.content
    return {"answer": answer, "citations": citations}
