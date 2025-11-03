import os
import uuid
import tempfile
from typing import List, Dict, Any, Optional
from fastapi import FastAPI, Body, UploadFile, File, Form, HTTPException
from fastapi.responses import RedirectResponse, HTMLResponse
from pydantic import BaseModel
from dotenv import load_dotenv
import io
from pathlib import Path

from qdrant_client import QdrantClient
from qdrant_client.http.models import Filter, SearchRequest, PointStruct, VectorParams, Distance, FieldCondition, MatchValue

# Document processing imports
import PyPDF2
import numpy as np

from openai import OpenAI

load_dotenv()

app = FastAPI(title="PDF Resume Analyzer", version="1.0.0", 
              description="AI-powered PDF resume analysis system with intelligent Q&A")

# Env
QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
COLLECTION = os.getenv("QDRANT_COLLECTION", "resumes")
EMBED_MODEL_NAME = "nomic-embed-text"
TOP_K = int(os.getenv("TOP_K", "5"))

OLLAMA_BASE = os.getenv("OLLAMA_OPENAI_BASE_URL", "http://localhost:11434/v1")
OLLAMA_KEY = os.getenv("OLLAMA_API_KEY", "ollama")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:1b-instruct-q4_0")

# Clients
qdrant = QdrantClient(url=QDRANT_URL)
openai_client = OpenAI(base_url=OLLAMA_BASE, api_key=OLLAMA_KEY)

# Utility functions
def embed(texts: list[str]):
    """Generate embeddings using Ollama"""
    resp = openai_client.embeddings.create(model=EMBED_MODEL_NAME, input=texts)
    return [d.embedding for d in resp.data]

def chunk_text(text: str, max_chars: int = 800, overlap: int = 100):
    """Split text into overlapping chunks"""
    chunks = []
    start = 0
    while start < len(text):
        end = start + max_chars
        chunk = text[start:end]
        if chunk.strip():
            chunks.append(chunk.strip())
        start = end - overlap if end < len(text) else end
    return chunks

def extract_text_from_pdf(file_content: bytes) -> str:
    """Extract text from PDF file"""
    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing PDF: {str(e)}")

def ensure_collection(dim: int):
    """Ensure the collection exists"""
    try:
        collections = qdrant.get_collections().collections
        collection_names = [c.name for c in collections]
        
        if COLLECTION not in collection_names:
            qdrant.create_collection(
                collection_name=COLLECTION,
                vectors_config=VectorParams(size=dim, distance=Distance.COSINE),
            )
            print(f"Created collection '{COLLECTION}' (dim={dim})")
        else:
            print(f"Collection '{COLLECTION}' already exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error with vector database: {str(e)}")

def store_resume_vectors(text: str, source_id: str, source_type: str = "resume"):
    """Store resume text as vectors in Qdrant"""
    chunks = chunk_text(text)
    if not chunks:
        raise HTTPException(status_code=400, detail="No text content found to process")
    
    # Generate embeddings
    embeddings = embed(chunks)
    dim = len(embeddings[0])
    
    # Ensure collection exists
    ensure_collection(dim)
    
    # Create points
    points = []
    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        point_id = str(uuid.uuid4())
        points.append(
            PointStruct(
                id=point_id,
                vector=embedding,
                payload={
                    "doc_id": f"{source_id}#{i+1}",
                    "source_id": source_id,
                    "source_type": source_type,
                    "text": chunk,
                    "chunk_index": i
                }
            )
        )
    
    # Store in Qdrant
    qdrant.upsert(collection_name=COLLECTION, points=points)
    return len(points)

# Pydantic models
class ChatRequest(BaseModel):
    question: str
    source_id: Optional[str] = None  # Filter by specific resume

class AnalysisResponse(BaseModel):
    message: str
    source_id: str
    chunks_processed: int

class ChatResponse(BaseModel):
    answer: str
    citations: List[Dict[str, Any]]
    sources_used: List[str]

# API Endpoints
@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/ui")

@app.get("/ui", response_class=HTMLResponse, include_in_schema=False)
def ui():
    """Serve the interactive testing UI"""
    # Get the project root directory (parent of app directory)
    app_dir = Path(__file__).parent
    project_root = app_dir.parent
    
    # Try to find pdf_resume_ui.html first, then fall back to other UI files
    pdf_ui_path = project_root / "pdf_resume_ui.html"
    resume_ui_path = project_root / "resume_ui.html"
    test_ui_path = project_root / "test_ui.html"
    
    try:
        if pdf_ui_path.exists():
            with open(pdf_ui_path, "r", encoding="utf-8") as f:
                return HTMLResponse(content=f.read())
        elif resume_ui_path.exists():
            with open(resume_ui_path, "r", encoding="utf-8") as f:
                return HTMLResponse(content=f.read())
        elif test_ui_path.exists():
            with open(test_ui_path, "r", encoding="utf-8") as f:
                return HTMLResponse(content=f.read())
        else:
            return HTMLResponse(content=f"<h1>UI file not found</h1><p>Checked paths:<br>- {pdf_ui_path}<br>- {resume_ui_path}<br>- {test_ui_path}</p>")
    except Exception as e:
        return HTMLResponse(content=f"<h1>Error loading UI</h1><p>Error: {str(e)}</p><p>Working directory: {os.getcwd()}</p><p>Project root: {project_root}</p>")

@app.get("/health")
def health():
    return {"ok": True, "service": "PDF Resume Analyzer"}

@app.post("/upload-resume", response_model=AnalysisResponse)
async def upload_resume(
    file: UploadFile = File(...),
    source_id: Optional[str] = Form(None)
):
    """Upload and analyze a PDF resume"""
    
    # Validate file type - PDF only
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    
    # Generate source ID if not provided
    if not source_id:
        source_id = f"resume_{uuid.uuid4().hex[:8]}"
    
    # Read file content
    file_content = await file.read()
    
    # Extract text from PDF
    text = extract_text_from_pdf(file_content)
    
    if not text.strip():
        raise HTTPException(status_code=400, detail="No text content found in the PDF file")
    
    # Store in vector database
    chunks_processed = store_resume_vectors(text, source_id, "resume")
    
    return AnalysisResponse(
        message=f"PDF resume successfully processed and stored",
        source_id=source_id,
        chunks_processed=chunks_processed
    )

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    """Chat with the PDF resume analyzer"""
    
    # Generate query embedding
    q_vec = embed([req.question])[0]
    
    # Search Qdrant (optionally filter by source_id)
    search_filter = None
    if req.source_id:
        search_filter = Filter(
            must=[
                FieldCondition(
                    key="source_id",
                    match=MatchValue(value=req.source_id)
                )
            ]
        )
    
    results = qdrant.search(
        collection_name=COLLECTION,
        query_vector=q_vec,
        limit=TOP_K,
        query_filter=search_filter
    )
    
    if not results:
        return ChatResponse(
            answer="I couldn't find any relevant information to answer your question. Please make sure you have uploaded a PDF resume first.",
            citations=[],
            sources_used=[]
        )
    
    # Build context and citations
    contexts = []
    citations = []
    sources_used = set()
    
    for r in results:
        payload = r.payload or {}
        text = payload.get("text", "")
        doc_id = payload.get("doc_id", "unknown")
        source_id = payload.get("source_id", "unknown")
        source_type = payload.get("source_type", "unknown")
        
        contexts.append(text)
        citations.append({
            "doc_id": doc_id,
            "source_id": source_id,
            "source_type": source_type,
            "score": r.score
        })
        sources_used.add(f"{source_id} ({source_type})")
    
    context_block = "\n\n---\n".join(contexts)
    
    # Create specialized prompt for resume analysis
    prompt = f"""You are an expert resume and career analyst. Use the provided resume information to answer the user's question accurately and professionally.

Resume Information:
{context_block}

Question: {req.question}

Please provide a detailed, professional answer based on the resume information. Include specific examples and details from the context when relevant. If the information is not available in the context, clearly state that."""

    # Call Ollama
    try:
        resp = openai_client.chat.completions.create(
            model=OLLAMA_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=256,
            extra_body={
                "options": {
                    "num_thread": 2,
                    "num_ctx": 1024,
                    "num_batch": 32,
                    "keep_alive": "5m"
                }
            }
        )
        answer = resp.choices[0].message.content
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")
    
    return ChatResponse(
        answer=answer,
        citations=citations,
        sources_used=list(sources_used)
    )

@app.get("/sources")
def list_sources():
    """List all stored resumes and profiles"""
    try:
        # Get all points to extract unique source IDs
        scroll_result = qdrant.scroll(
            collection_name=COLLECTION,
            limit=1000,  # Adjust based on expected number of resumes
            with_payload=True,
            with_vectors=False
        )
        
        sources = {}
        for point in scroll_result[0]:
            payload = point.payload or {}
            source_id = payload.get("source_id", "unknown")
            source_type = payload.get("source_type", "unknown")
            
            if source_id not in sources:
                sources[source_id] = {
                    "source_id": source_id,
                    "source_type": source_type,
                    "chunks": 0
                }
            sources[source_id]["chunks"] += 1
        
        return {"sources": list(sources.values())}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving sources: {str(e)}")

@app.delete("/sources/{source_id}")
def delete_source(source_id: str):
    """Delete a specific resume/profile from the database"""
    try:
        # Find and delete all points for this source
        scroll_result = qdrant.scroll(
            collection_name=COLLECTION,
            scroll_filter=Filter(
                must=[
                    FieldCondition(
                        key="source_id",
                        match=MatchValue(value=source_id)
                    )
                ]
            ),
            limit=1000,
            with_payload=False,
            with_vectors=False
        )
        
        point_ids = [point.id for point in scroll_result[0]]
        
        if not point_ids:
            raise HTTPException(status_code=404, detail=f"Source '{source_id}' not found")
        
        qdrant.delete(
            collection_name=COLLECTION,
            points_selector=point_ids
        )
        
        return {"message": f"Deleted {len(point_ids)} chunks for source '{source_id}'"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting source: {str(e)}")
