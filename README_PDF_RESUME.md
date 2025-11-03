# PDF Resume Analyzer

A specialized AI-powered system for analyzing PDF resumes with intelligent question & answer capabilities.

## Features

✅ **PDF Only**: Upload and analyze PDF resume files  
✅ **AI Analysis**: Ask questions about experience, skills, education  
✅ **Multiple Resumes**: Compare different candidates  
✅ **Smart Search**: Vector-based semantic search  
✅ **Modern UI**: Drag & drop interface with real-time chat  

## Quick Start

### 1. Prerequisites
- Python 3.8+
- Docker Desktop (for Qdrant vector database)
- Ollama with required models

### 2. Setup Ollama Models
```powershell
# Install embedding model
ollama pull nomic-embed-text

# Install chat model
ollama pull llama3.2:1b-instruct-q4_0
```

### 3. Start Qdrant Database
```powershell
cd llmops-lab
docker-compose up -d
```

### 4. Install Dependencies
```powershell
# From project root
.\.venv\Scripts\Activate.ps1
pip install -r .\llmops-lab\requirements.txt
```

### 5. Run the Application
```powershell
cd llmops-lab
python -m uvicorn app.main:app --reload --port 8009
```

### 6. Open the Interface
Navigate to: http://127.0.0.1:8009

## Usage Guide

### Upload PDF Resume
1. Drag & drop a PDF file into the upload area
2. Optionally provide a custom Resume ID
3. Click "Upload PDF Resume"
4. Wait for processing confirmation

### Ask Questions
- **Experience**: "What programming languages does this person know?"
- **Education**: "What is their educational background?"
- **Skills**: "Tell me about their technical skills"
- **Career**: "Describe their work experience"
- **Comparison**: "Compare the experience of John vs Sarah"

### Manage Resumes
- View all stored resumes in the sidebar
- Filter questions by specific resume
- Delete resumes when no longer needed

## API Endpoints

### Core Functionality
- `GET /` - Serve the web interface
- `POST /upload-resume` - Upload and analyze PDF resume
- `POST /chat` - Ask questions about resumes
- `GET /sources` - List all stored resumes
- `DELETE /sources/{source_id}` - Delete specific resume

### Health & Documentation
- `GET /health` - Health check
- `GET /docs` - API documentation
- `GET /ui` - Alternative UI endpoint

## Technology Stack

- **Backend**: FastAPI (Python web framework)
- **AI/ML**: Ollama (local LLM) + nomic-embed-text (embeddings)
- **Database**: Qdrant (vector database)
- **Documents**: PyPDF2 (PDF processing)
- **Frontend**: Vanilla HTML/CSS/JavaScript

## Configuration

Environment variables in `.env`:
```env
QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=resumes
OLLAMA_OPENAI_BASE_URL=http://localhost:11434/v1
OLLAMA_API_KEY=ollama
OLLAMA_MODEL=llama3.2:1b-instruct-q4_0
TOP_K=5
```

## Troubleshooting

### Common Issues
1. **"Module not found" errors**: Ensure virtual environment is activated
2. **Qdrant connection failed**: Check Docker Desktop is running
3. **Ollama not responding**: Verify models are pulled and service is running
4. **PDF processing errors**: Ensure files are valid PDF documents

### Health Checks
```powershell
# Check Qdrant
curl http://localhost:6333/health

# Check Ollama
curl http://localhost:11434/api/version

# Check Application
curl http://localhost:8009/health
```

## Development

### Project Structure
```
llmops-lab/
├── app/
│   ├── main.py              # FastAPI application
│   └── __init__.py
├── pdf_resume_ui.html       # Web interface
├── requirements.txt         # Python dependencies
├── docker-compose.yml       # Qdrant setup
└── .env                     # Configuration
```

### Testing
```powershell
# Test PDF upload
curl -X POST "http://localhost:8009/upload-resume" -F "file=@resume.pdf"

# Test chat
curl -X POST "http://localhost:8009/chat" -H "Content-Type: application/json" -d '{"question":"What is this person'\''s experience?"}'
```

## Limitations

- **PDF Only**: Currently supports PDF files exclusively
- **Local Processing**: All data stays on your machine
- **Single Language**: Optimized for English resumes
- **Ollama Dependency**: Requires local Ollama installation

## Migration from Previous Version

If upgrading from the multi-format version:
1. Existing resume data in Qdrant will continue to work
2. LinkedIn and Word document functionality has been removed
3. UI has been simplified for PDF-only workflow
4. API endpoints remain compatible for PDF uploads

---

**Note**: This is a simplified version focused on reliable PDF resume processing. The LinkedIn scraping functionality was removed due to access limitations and compliance considerations.