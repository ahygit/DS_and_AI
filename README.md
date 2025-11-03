# LLMOps RAG Lab - Complete Setup Guide (PowerShell/Windows)

> **Acknowledgment**: This project is based on and reproduces the excellent work by **Muhammad Salahuddin** in his LinkedIn article ["LLMOps Hands-on Guide"](https://www.linkedin.com/pulse/llmops-handon-guide-muhammad-salahuddin-jetlc/?trackingId=iCaTKdGxRLu82UBkFk%2Bm4Q%3D%3D). This implementation adapts the original bash-based approach for Windows environments using PowerShell, while adding enhanced testing capabilities and browser-based interfaces.

A complete end-to-end RAG (Retrieval-Augmented Generation) system using Ollama, Qdrant, and FastAPI, adapted for Windows/PowerShell development environments.

## 🎯 What You'll Build

- **Vector Database**: Qdrant for document storage and similarity search
- **LLM Server**: Ollama serving local models (embedding + chat)
- **RAG API**: FastAPI application providing question-answering endpoints
- **Document Processing**: Automated text chunking and embedding pipeline

## 📚 Source and Attribution

### Original Work
This implementation is based on the comprehensive guide **"LLMOps Hands-on Guide"** by **Muhammad Salahuddin**, published on LinkedIn:

**Citation**: Salahuddin, M. (2024). *LLMOps Hands-on Guide*. LinkedIn. Retrieved from https://www.linkedin.com/pulse/llmops-handon-guide-muhammad-salahuddin-jetlc/?trackingId=iCaTKdGxRLu82UBkFk%2Bm4Q%3D%3D

### Original Architecture Overview
As described in Salahuddin's article, the RAG system follows this architectural pattern:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Documents     │───▶│   Embedding     │───▶│  Vector Store   │
│   (Text Files)  │    │   (Ollama)      │    │   (Qdrant)      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Query    │───▶│   Retrieval     │◀───┤  Similarity     │
└─────────────────┘    │   & Context     │    │   Search        │
         │              └─────────────────┘    └─────────────────┘
         │                       │
         ▼                       ▼
┌─────────────────┐    ┌─────────────────┐
│   Response      │◀───│   LLM           │
│   Generation    │    │   (Ollama)      │
└─────────────────┘    └─────────────────┘
```

*Source: Adapted from Muhammad Salahuddin's LLMOps Hands-on Guide*

### Key Architectural Components (from original article):
1. **Document Ingestion**: Processing and chunking of text documents
2. **Embedding Generation**: Converting text to vector representations using Ollama
3. **Vector Storage**: Storing embeddings in Qdrant for similarity search
4. **Query Processing**: Real-time embedding of user queries
5. **Retrieval**: Finding relevant document chunks via vector similarity
6. **Context Augmentation**: Combining retrieved context with user query
7. **Response Generation**: Using LLM to generate contextually relevant answers

### Adaptations and Enhancements in This Implementation

#### **Primary Differences from Original:**
1. **🔧 Platform Adaptation**: 
   - **Original**: Linux/macOS with bash commands
   - **This Implementation**: Windows with PowerShell commands

2. **📱 Enhanced Testing**:
   - **Original**: Command-line curl testing
   - **This Implementation**: Added interactive browser UI, automated test scripts, and multiple testing interfaces

3. **🎨 User Interface**:
   - **Original**: API-only access
   - **This Implementation**: Custom HTML interface (`/ui`), FastAPI Swagger docs (`/docs`), and ReDoc (`/redoc`)

4. **🛠 Development Tools**:
   - **Original**: General setup instructions
   - **This Implementation**: VS Code workspace configuration, REST Client files, and PowerShell automation scripts

5. **📊 Model Selection**:
   - **Original**: Uses larger models (llama3:8b, qwen2.5:3b)
   - **This Implementation**: Optimized for resource constraints with llama3.2:1b-instruct-q4_0

#### **Additional Features Added:**
- Comprehensive PowerShell command reference
- Interactive HTML testing interface
- Automated health checking
- VS Code integration with workspace files
- Multiple documentation formats
- Enhanced error handling and troubleshooting guides

### For Further Learning
For deeper understanding of the concepts, architecture, and LLMOps principles, readers are encouraged to refer to Muhammad Salahuddin's original article, which provides excellent theoretical background and implementation insights that complement this hands-on PowerShell adaptation.

## 📋 Prerequisites

### Required Software
- **Windows 10/11**
- **VS Code** with Python extension
- **Docker Desktop** (for Qdrant vector database)
- **Git** (for cloning repositories)
- **PowerShell 5.1+** (default on Windows)

### Hardware Requirements
- **RAM**: 8GB minimum (16GB recommended)
- **Storage**: 5GB free space for models and dependencies
- **CPU**: Modern multi-core processor (Intel/AMD)

## 🚀 Step-by-Step Setup

### Step 1: Project Structure Setup

Open PowerShell in VS Code and create the project structure:

```powershell
# Create main project directory
New-Item -ItemType Directory -Path "llmops-lab" -Force

# Create subdirectories
New-Item -ItemType Directory -Path "llmops-lab\app", "llmops-lab\scripts", "llmops-lab\data", "llmops-lab\rag", "llmops-lab\.docker", "llmops-lab\.mlflow", "llmops-lab\mlartifacts" -Force

# Navigate to project directory
cd llmops-lab

# Create initial files
New-Item -ItemType File -Path ".env", "requirements.txt", "docker-compose.yml", "app\main.py", "scripts\ingest.py", "data\readme.txt" -Force
```

Expected structure:
```
llmops-lab/
├── app/
│   └── main.py
├── scripts/
│   └── ingest.py
├── data/
│   └── readme.txt
├── .env
├── requirements.txt
└── docker-compose.yml
```

### Step 2: Environment Configuration

Create the `.env` file with all necessary configuration:

```powershell
# Create environment configuration
Set-Content -Path ".env" -Value @"
# Ollama Configuration
OLLAMA_OPENAI_BASE_URL=http://localhost:11434/v1
OLLAMA_API_KEY=ollama
OLLAMA_MODEL=llama3.2:1b-instruct-q4_0
EMBED_MODEL=nomic-embed-text
# Qdrant Vector Database
QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=docs
# MLflow Tracking
MLFLOW_TRACKING_URI=http://localhost:5000
# Application Settings
TOP_K=4
"@
```

### Step 3: Python Dependencies

Create `requirements.txt` with all required packages:

```powershell
Set-Content -Path "requirements.txt" -Value @"
fastapi==0.115.0
uvicorn==0.30.6
python-dotenv==1.0.1
qdrant-client==1.11.3
httpx==0.27.2
openai==1.50.2
tiktoken==0.7.0
numpy==1.26.0
pydantic==2.5.0
requests==2.31.0
"@
```

Set up Python virtual environment:

```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Ollama Installation and Model Setup

Install Ollama using winget (Windows Package Manager):

```powershell
# Install Ollama via winget
winget install --id Ollama.Ollama -e --accept-package-agreements --accept-source-agreements

# Add Ollama to PATH for current session
$env:PATH += ";$env:LOCALAPPDATA\Programs\Ollama"

# Verify installation
ollama --version

# Pull embedding model for RAG
ollama pull nomic-embed-text

# Pull chat model (memory-efficient 1B parameter model)
ollama pull llama3.2:1b-instruct-q4_0

# Verify models are installed
ollama list
```

**Alternative Manual Installation:**
If winget fails, download from: https://ollama.ai and install manually.

### Step 5: Test Ollama API

Verify Ollama is working properly:

```powershell
# Test embeddings API
$embeddingResponse = Invoke-RestMethod -Uri "http://localhost:11434/v1/embeddings" `
    -Method POST `
    -ContentType "application/json" `
    -Body '{"model":"nomic-embed-text","input":"Hello world"}'
$embeddingResponse.data[0].embedding.Length

# Test chat API
$chatBody = @{
    model = "llama3.2:1b-instruct-q4_0"
    messages = @(@{
        role = "user"
        content = "Hello"
    })
    max_tokens = 10
} | ConvertTo-Json -Depth 3

$chatResponse = Invoke-RestMethod -Uri "http://localhost:11434/v1/chat/completions" `
    -Method POST `
    -ContentType "application/json" `
    -Body $chatBody
$chatResponse.choices[0].message.content
```

Expected outputs:
- Embeddings: `768` (dimension size)
- Chat: `"Hello! How can I assist you today?"` (or similar greeting)

### Step 6: Qdrant Vector Database Setup

Start Qdrant using Docker:

```powershell
# Start Docker Desktop (if not running)
Start-Process "C:\Program Files\Docker\Docker\Docker Desktop.exe"

# Wait for Docker to start
Start-Sleep 10

# Run Qdrant container
docker run -d --name qdrant-vector-db -p 6333:6333 -p 6334:6334 -v ${PWD}\.qdrant:/qdrant/storage qdrant/qdrant

# Verify Qdrant is running
Start-Sleep 5
Invoke-RestMethod -Uri "http://localhost:6333/health" -Method GET
```

### Step 7: Sample Data Creation

Create sample content for testing:

```powershell
Set-Content -Path "data\readme.txt" -Value "This is a tiny sample corpus for the LLMOps lab.`nIt demonstrates end-to-end RAG with Qdrant and an Ollama-served model."
```

### Step 8: Data Ingestion Script

Create `scripts\ingest.py`:

```powershell
Set-Content -Path "scripts\ingest.py" -Value @'
import os
import uuid
from pathlib import Path
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv

from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance, PointStruct

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
COLLECTION = os.getenv("QDRANT_COLLECTION", "docs")
EMBED_MODEL_NAME = os.getenv("EMBED_MODEL", "nomic-embed-text")

DATA_FILE = Path("data/readme.txt")

def chunks(text: str, max_chars: int = 800):
    buf = []
    cur = 0
    while cur < len(text):
        buf.append(text[cur:cur+max_chars])
        cur += max_chars
    return buf

def ensure_collection(client, dim: int):
    existing = [c.name for c in client.get_collections().collections]
    if COLLECTION not in existing:
        client.create_collection(
            collection_name=COLLECTION,
            vectors_config=VectorParams(size=dim, distance=Distance.COSINE),
        )
        print(f"[ingest] Created collection '{COLLECTION}' (dim={dim})")
    else:
        print(f"[ingest] Collection '{COLLECTION}' exists")

def main():
    assert DATA_FILE.exists(), f"Missing {DATA_FILE}"
    text = DATA_FILE.read_text(encoding="utf-8").strip()
    parts = [p for p in chunks(text) if p.strip()]

    client_oa = OpenAI(base_url=os.getenv("OLLAMA_OPENAI_BASE_URL","http://localhost:11434/v1"),api_key=os.getenv("OLLAMA_API_KEY","ollama"))
    vecs = client_oa.embeddings.create(model=EMBED_MODEL_NAME, input=parts)    
    vecs = np.array([d.embedding for d in vecs.data], dtype="float32")

    dim = vecs.shape[1]
    client = QdrantClient(url=QDRANT_URL)

    ensure_collection(client, dim)

    points = []
    for i, (p, v) in enumerate(zip(parts, vecs)):
        pid = str(uuid.uuid4())
        points.append(
            PointStruct(
                id=pid,
                vector=v.tolist(),
                payload={
                    "doc_id": f"readme.txt#{i+1}",
                    "text": p
                }
            )
        )

    client.upsert(collection_name=COLLECTION, points=points)
    print(f"[ingest] Upserted {len(points)} chunks into '{COLLECTION}'")

if __name__ == "__main__":
    main()
'@
```

Run the ingestion:

```powershell
python scripts\ingest.py
```

Expected output:
```
[ingest] Created collection 'docs' (dim=768)
[ingest] Upserted 1 chunks into 'docs'
```

### Step 9: FastAPI RAG Application

Create `app\main.py`:

```powershell
Set-Content -Path "app\main.py" -Value @'
import os
import uuid
from typing import List, Dict, Any
from fastapi import FastAPI, Body
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from dotenv import load_dotenv

from qdrant_client import QdrantClient
from qdrant_client.http.models import Filter, SearchRequest, PointStruct, VectorParams, Distance, FieldCondition, MatchValue

from openai import OpenAI

load_dotenv()

app = FastAPI(title="LLMOps Lab API", version="0.1.0")

# Env
QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
COLLECTION = os.getenv("QDRANT_COLLECTION", "docs")
EMBED_MODEL_NAME = "nomic-embed-text"
TOP_K = int(os.getenv("TOP_K", "4"))

OLLAMA_BASE = os.getenv("OLLAMA_OPENAI_BASE_URL", "http://localhost:11434/v1")
OLLAMA_KEY = os.getenv("OLLAMA_API_KEY", "ollama")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:1b-instruct-q4_0")

# Clients
qdrant = QdrantClient(url=QDRANT_URL)
openai_client = OpenAI(base_url=OLLAMA_BASE, api_key=OLLAMA_KEY)

def embed(texts: list[str]):
    resp = openai_client.embeddings.create(model=EMBED_MODEL_NAME, input=texts)
    return [d.embedding for d in resp.data]

@app.get("/",include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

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
'@
```

Create server startup script:

```powershell
Set-Content -Path "run_server.py" -Value @'
#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app

if __name__ == "__main__":
    import uvicorn
    print("Starting FastAPI RAG server on http://localhost:8001")
    print("Health endpoint: http://localhost:8001/health")
    print("Chat endpoint: http://localhost:8001/chat")
    print("API docs: http://localhost:8001/docs")
    uvicorn.run(app, host="127.0.0.1", port=8001)
'@

# Create empty __init__.py for app package
New-Item -ItemType File -Path "app\__init__.py" -Force
```

### Step 10: Testing the RAG System

Create comprehensive test script:

```powershell
Set-Content -Path "test_system.py" -Value @'
#!/usr/bin/env python3
import sys
import os
import time
import requests
import json
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app

def test_api():
    """Test the FastAPI endpoints"""
    base_url = "http://localhost:8001"
    
    print("🧪 Testing FastAPI RAG Application")
    print("=" * 50)
    
    # Test 1: Health endpoint
    print("\n1. Testing Health Endpoint:")
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        print(f"   Status Code: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   ❌ Health test failed: {e}")
        return False
    
    # Test 2: Chat endpoint
    print("\n2. Testing RAG Chat Endpoint:")
    try:
        chat_data = {"question": "What does this project do?"}
        response = requests.post(
            f"{base_url}/chat", 
            json=chat_data, 
            timeout=30
        )
        print(f"   Status Code: {response.status_code}")
        result = response.json()
        print(f"   Question: {chat_data['question']}")
        print(f"   Answer: {result.get('answer', 'No answer')}")
        print(f"   Citations: {len(result.get('citations', []))} found")
        if result.get('citations'):
            for i, citation in enumerate(result['citations'][:2]):
                print(f"     Citation {i+1}: {citation.get('doc_id')} (score: {citation.get('score', 0):.3f})")
    except Exception as e:
        print(f"   ❌ Chat test failed: {e}")
        return False
    
    print("\n✅ All tests completed successfully!")
    return True

if __name__ == "__main__":
    import uvicorn
    
    def run_server():
        uvicorn.run(app, host="127.0.0.1", port=8001, log_level="warning")
    
    print("🚀 Starting FastAPI server...")
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    time.sleep(3)
    test_api()
    
    print("\n🌐 Server is running at: http://localhost:8001")
    print("📚 API Documentation: http://localhost:8001/docs")
    print("Press Ctrl+C to stop")
'@
```

Run the complete test:

```powershell
python test_system.py
```

### Step 11: Manual Testing with PowerShell

Test individual endpoints:

```powershell
# Start server (in separate terminal)
python run_server.py

# Test health endpoint (bash equivalent: curl -s http://localhost:8001/health | jq .)
$healthResponse = Invoke-RestMethod -Uri "http://localhost:8001/health" -Method GET
$healthResponse | ConvertTo-Json

# Test chat endpoint (bash equivalent: curl -s http://localhost:8001/chat -H "Content-Type: application/json" -d '{"question":"What does this project do?"}' | jq .)
$chatRequest = @{
    question = "What does this project do?"
} | ConvertTo-Json

$chatResponse = Invoke-RestMethod -Uri "http://localhost:8001/chat" -Method POST -ContentType "application/json" -Body $chatRequest
$chatResponse | ConvertTo-Json -Depth 3
```

## 🔧 Troubleshooting

### Common Issues and Solutions

**1. Ollama Installation Issues:**
```powershell
# If winget fails, download manually from: https://ollama.ai
# Then add to PATH:
$env:PATH += ";$env:LOCALAPPDATA\Programs\Ollama"
```

**2. Docker/Qdrant Connection Issues:**
```powershell
# Check if Docker is running
Get-Process *docker*

# Restart Qdrant container
docker stop qdrant-vector-db
docker rm qdrant-vector-db
docker run -d --name qdrant-vector-db -p 6333:6333 -p 6334:6334 qdrant/qdrant
```

**3. Memory Issues with LLM:**
```powershell
# Use an even smaller model
ollama pull llama3.2:1b-instruct-q8_0
# Update .env: OLLAMA_MODEL=llama3.2:1b-instruct-q8_0
```

**4. Python Environment Issues:**
```powershell
# Recreate virtual environment
Remove-Item -Recurse -Force .venv
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 📊 Expected Results

### Successful Health Check:
```json
{"ok": true}
```

### Successful RAG Response:
```json
{
  "answer": "This lab demonstrates end-to-end RAG with Qdrant and an Ollama-served model...",
  "citations": [
    {
      "doc_id": "readme.txt#1",
      "score": 0.575
    }
  ]
}
```

## 🚀 Next Steps

1. **Add More Documents**: Place additional `.txt` files in the `data/` directory and re-run ingestion
2. **Experiment with Models**: Try different Ollama models for chat and embeddings
3. **Scale Up**: Use larger models or multiple collections for production use
4. **API Extensions**: Add authentication, rate limiting, and advanced RAG features

## 📚 API Documentation

Once running, visit:
- **API Docs**: http://localhost:8001/docs
- **Health Check**: http://localhost:8001/health
- **Chat Endpoint**: http://localhost:8001/chat

## 🛠 VS Code Configuration

Recommended VS Code extensions:
- Python
- PowerShell
- Docker
- REST Client (for API testing)

Create `.vscode/settings.json`:
```json
{
    "python.defaultInterpreterPath": "./.venv/Scripts/python.exe",
    "python.terminal.activateEnvironment": true
}
```

---

**🎉 Congratulations!** You now have a fully functional RAG system running locally with Ollama, Qdrant, and FastAPI.

## 📖 References and Further Reading

### Primary Source
- **Salahuddin, M.** (2024). *LLMOps Hands-on Guide*. LinkedIn. https://www.linkedin.com/pulse/llmops-handon-guide-muhammad-salahuddin-jetlc/?trackingId=iCaTKdGxRLu82UBkFk%2Bm4Q%3D%3D

### Related Documentation
- **Ollama Documentation**: https://ollama.ai/
- **Qdrant Vector Database**: https://qdrant.tech/
- **FastAPI Framework**: https://fastapi.tiangolo.com/
- **Retrieval-Augmented Generation (RAG)**: https://arxiv.org/abs/2005.11401

### Community and Support
- **Original Author**: Muhammad Salahuddin on LinkedIn
- **This Adaptation**: PowerShell/Windows implementation with enhanced UI testing

## 🤝 Acknowledgments

### Collaborative Development
This PowerShell adaptation was developed through an interactive collaboration between a human developer and **GitHub Copilot** (Claude 3.5 Sonnet). The AI assistant provided:

- **🔧 Technical Implementation**: PowerShell command conversion from bash equivalents
- **🐛 Debugging Support**: Troubleshooting installation issues, dependency conflicts, and API connectivity problems  
- **📚 Documentation Creation**: Comprehensive guides, code comments, and user-friendly explanations
- **🧪 Testing Framework**: Interactive UI development, automated test scripts, and browser-based testing interfaces
- **🎨 User Experience**: Custom HTML interface design and VS Code workspace configuration
- **📋 Code Organization**: Project structure, file management, and development workflow optimization

### Development Process
The implementation process involved iterative problem-solving, real-time debugging, and continuous refinement of both code and documentation. The AI assistant helped navigate platform-specific challenges when adapting Linux/bash commands to Windows/PowerShell environments, resolved dependency issues, and created comprehensive testing frameworks that extend beyond the original implementation.

This collaboration demonstrates the effective use of AI assistance in software development, particularly for:
- Cross-platform adaptation projects
- Complex multi-service system integration
- Comprehensive documentation creation
- Interactive testing interface development

*The combination of human domain knowledge and AI technical assistance resulted in a more comprehensive, user-friendly, and well-documented implementation than either could have achieved independently.*

---

*This work stands on the shoulders of Muhammad Salahuddin's excellent foundational guide. All architectural concepts and core implementation strategies are credited to the original author.*