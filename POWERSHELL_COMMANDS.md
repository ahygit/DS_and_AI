# PowerShell Commands Quick Reference - LLMOps RAG Lab

> **Source**: This implementation is based on Muhammad Salahuddin's ["LLMOps Hands-on Guide"](https://www.linkedin.com/pulse/llmops-handon-guide-muhammad-salahuddin-jetlc/?trackingId=iCaTKdGxRLu82UBkFk%2Bm4Q%3D%3D), adapted for Windows/PowerShell environments.
> 
> **Development**: Created through collaborative work between human developer and GitHub Copilot for PowerShell command conversion and debugging assistance.

This file contains all the PowerShell commands from the setup guide for easy copy-paste.

## Project Setup
```powershell
# Create project structure
New-Item -ItemType Directory -Path "llmops-lab" -Force
New-Item -ItemType Directory -Path "llmops-lab\app", "llmops-lab\scripts", "llmops-lab\data", "llmops-lab\rag", "llmops-lab\.docker", "llmops-lab\.mlflow", "llmops-lab\mlartifacts" -Force
cd llmops-lab
New-Item -ItemType File -Path ".env", "requirements.txt", "docker-compose.yml", "app\main.py", "scripts\ingest.py", "data\readme.txt" -Force
```

## Environment Configuration
```powershell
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

## Python Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Ollama Installation & Models
```powershell
# Install Ollama
winget install --id Ollama.Ollama -e --accept-package-agreements --accept-source-agreements

# Add to PATH
$env:PATH += ";$env:LOCALAPPDATA\Programs\Ollama"

# Pull models
ollama pull nomic-embed-text
ollama pull llama3.2:1b-instruct-q4_0

# Verify
ollama list
```

## Test Ollama API
```powershell
# Test embeddings
$embeddingResponse = Invoke-RestMethod -Uri "http://localhost:11434/v1/embeddings" -Method POST -ContentType "application/json" -Body '{"model":"nomic-embed-text","input":"Hello world"}'
$embeddingResponse.data[0].embedding.Length

# Test chat
$chatBody = @{ model = "llama3.2:1b-instruct-q4_0"; messages = @(@{ role = "user"; content = "Hello" }); max_tokens = 10 } | ConvertTo-Json -Depth 3
$chatResponse = Invoke-RestMethod -Uri "http://localhost:11434/v1/chat/completions" -Method POST -ContentType "application/json" -Body $chatBody
$chatResponse.choices[0].message.content
```

## Qdrant Setup
```powershell
# Start Qdrant
docker run -d --name qdrant-vector-db -p 6333:6333 -p 6334:6334 -v ${PWD}\.qdrant:/qdrant/storage qdrant/qdrant

# Verify
Start-Sleep 5
Invoke-RestMethod -Uri "http://localhost:6333/health" -Method GET
```

## Sample Data
```powershell
Set-Content -Path "data\readme.txt" -Value "This is a tiny sample corpus for the LLMOps lab.`nIt demonstrates end-to-end RAG with Qdrant and an Ollama-served model."
```

## Run Ingestion
```powershell
python scripts\ingest.py
```

## Start FastAPI Server
```powershell
python run_server.py
```

## Test RAG System
```powershell
# Health check
$healthResponse = Invoke-RestMethod -Uri "http://localhost:8001/health" -Method GET
$healthResponse | ConvertTo-Json

# Chat test
$chatRequest = @{ question = "What does this project do?" } | ConvertTo-Json
$chatResponse = Invoke-RestMethod -Uri "http://localhost:8001/chat" -Method POST -ContentType "application/json" -Body $chatRequest
$chatResponse | ConvertTo-Json -Depth 3
```

## Complete System Test
```powershell
python test_system.py
```

## Troubleshooting Commands
```powershell
# Check processes
Get-Process *docker*
Get-Process *ollama*

# Restart Qdrant
docker stop qdrant-vector-db
docker rm qdrant-vector-db
docker run -d --name qdrant-vector-db -p 6333:6333 -p 6334:6334 qdrant/qdrant

# Check Python environment
python --version
pip list

# Recreate virtual environment
Remove-Item -Recurse -Force .venv
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```