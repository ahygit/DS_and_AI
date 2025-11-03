# Resume & LinkedIn Profile Analyzer - Complete Setup Guide

> **Note**: This application is an enhanced version of the original LLMOps RAG system, adapted specifically for resume and LinkedIn profile analysis.

An AI-powered application that analyzes resumes and LinkedIn profiles, creating a vector database for intelligent question-answering about candidates' experience, skills, and background.

## 🚀 Features

- **Resume Upload**: Upload PDF or Word documents for analysis
- **LinkedIn Profile Analysis**: Extract and analyze public LinkedIn profile information  
- **Intelligent Q&A**: Ask questions about experience, skills, education, and achievements
- **Vector Search**: Semantic search through resume content using embeddings
- **Multi-Source Support**: Analyze multiple resumes/profiles simultaneously
- **Interactive UI**: User-friendly web interface for uploads and chat
- **REST API**: Complete API for integration with other systems

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Resume/PDF    │───▶│  Document       │───▶│   Embedding     │
│   LinkedIn URL  │    │  Processing     │    │   (Ollama)      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
                                                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Query    │───▶│   Vector        │◀───│  Qdrant Vector  │
└─────────────────┘    │   Search        │    │   Database      │
         │              └─────────────────┘    └─────────────────┘
         │                       │
         ▼                       ▼
┌─────────────────┐    ┌─────────────────┐
│   AI Response   │◀───│   Context +     │
│   with Sources  │    │   LLM (Ollama)  │
└─────────────────┘    └─────────────────┘
```

## 📋 Prerequisites

- **Python 3.9+**
- **Docker Desktop** (for Qdrant vector database)
- **Ollama** (for local LLM serving)
- **Git** (for version control)

## 🛠️ Setup Instructions

### Step 1: Clone and Navigate to Project

```powershell
git clone https://github.com/ahygit/DS_and_AI.git
cd DS_and_AI
git checkout resume_query
```

### Step 2: Install Ollama

```powershell
# Download and install Ollama
Invoke-WebRequest -Uri "https://ollama.com/download/windows" -OutFile "ollama-windows.exe"
.\ollama-windows.exe
```

### Step 3: Pull Required Models

```powershell
# Pull embedding model
ollama pull nomic-embed-text

# Pull chat model (lightweight version)
ollama pull llama3.2:1b-instruct-q4_0
```

### Step 4: Start Qdrant Vector Database

```powershell
# Start Qdrant using Docker
docker run -d --name qdrant-resume -p 6333:6333 -v ${PWD}/.qdrant:/qdrant/storage qdrant/qdrant
```

### Step 5: Set Up Python Environment

```powershell
# Create virtual environment
python -m venv llmops_env

# Activate virtual environment
.\llmops_env\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Step 6: Start the Application

```powershell
# Start the FastAPI server
python run_server.py
```

## 🎯 Using the Application

### Web Interface
1. Open your browser and go to: http://localhost:8002/ui
2. Upload resume files (PDF/Word) or enter LinkedIn profile URLs
3. Ask questions about the candidates

### API Endpoints

#### Upload Resume
```powershell
# Upload a resume file
$form = @{
    file = Get-Item "path/to/resume.pdf"
    source_id = "john_doe_resume"
}
Invoke-RestMethod -Uri "http://localhost:8002/upload-resume" -Method Post -Form $form
```

#### Analyze LinkedIn Profile
```powershell
$body = @{
    url = "https://linkedin.com/in/username"
    source_id = "john_doe_linkedin"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8002/analyze-linkedin" -Method Post -Body $body -ContentType "application/json"
```

#### Ask Questions
```powershell
$body = @{
    question = "What programming languages does this person know?"
    source_id = "john_doe_resume"  # optional: filter by specific source
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8002/chat" -Method Post -Body $body -ContentType "application/json"
```

#### List Sources
```powershell
Invoke-RestMethod -Uri "http://localhost:8002/sources" -Method Get
```

## 🧪 Testing with Sample Data

Create sample resume data for testing:

```powershell
python scripts/create_sample_resumes.py
```

This creates sample profiles for:
- John Doe (Software Engineer)
- Sarah Smith (Marketing Manager)

## 💬 Example Questions

Once you have uploaded resumes or analyzed LinkedIn profiles, try these questions:

**Technical Skills:**
- "What programming languages does this person know?"
- "Tell me about their cloud platform experience"
- "What frameworks and technologies have they used?"

**Experience:**
- "How many years of experience do they have?"
- "What was their most recent role?"
- "Tell me about their leadership experience"

**Education & Certifications:**
- "What is their educational background?"
- "Do they have any certifications?"
- "What was their GPA?"

**Achievements:**
- "What are their key achievements?"
- "How much budget did they manage?"
- "What metrics did they improve?"

## 🔧 API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8002/docs
- **ReDoc**: http://localhost:8002/redoc

## 📁 Project Structure

```
llmops-lab/
├── app/
│   ├── __init__.py
│   └── main.py              # Main FastAPI application
├── scripts/
│   ├── ingest.py           # Original document ingestion
│   └── create_sample_resumes.py  # Sample data creation
├── data/                   # Data directory
├── resume_ui.html          # Resume analyzer web interface
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables
├── docker-compose.yml     # Docker configuration
└── README_RESUME.md       # This file
```

## 🔧 Configuration

Key environment variables in `.env`:

```env
# Ollama Configuration
OLLAMA_OPENAI_BASE_URL=http://localhost:11434/v1
OLLAMA_MODEL=llama3.2:1b-instruct-q4_0

# Qdrant Vector Database
QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=resumes

# Application Settings
TOP_K=5
```

## 🚨 Troubleshooting

### Common Issues

1. **Port Conflicts**
   ```powershell
   # Check if ports are in use
   netstat -an | findstr :8002
   netstat -an | findstr :6333
   netstat -an | findstr :11434
   ```

2. **Ollama Not Found**
   ```powershell
   # Add Ollama to PATH
   $env:PATH += ";C:\Users\$env:USERNAME\AppData\Local\Programs\Ollama"
   ```

3. **Docker Issues**
   ```powershell
   # Restart Docker Desktop
   # Check container status
   docker ps -a
   ```

4. **Memory Issues**
   - The application uses a lightweight model (1B parameters)
   - Ensure at least 4GB RAM available
   - Close other resource-intensive applications

## 🔒 LinkedIn Scraping Limitations

**Important Note**: LinkedIn profile scraping capabilities are limited due to:
- LinkedIn's anti-bot measures
- Rate limiting and IP blocking
- Terms of service restrictions

**Recommendations**:
- Use LinkedIn's official API for production applications
- Focus primarily on resume file uploads for reliable data processing
- Test with public profiles only

## 🤖 AI Model Information

- **Chat Model**: llama3.2:1b-instruct-q4_0 (1 billion parameters, quantized)
- **Embedding Model**: nomic-embed-text (specialized for text embeddings)
- **Context Window**: Optimized for resume-length documents
- **Performance**: Balanced for accuracy and speed on consumer hardware

## 📊 Performance Tips

- **File Size**: PDFs under 10MB work best
- **Resume Length**: 1-5 page resumes optimal
- **Concurrent Uploads**: Process one resume at a time for best performance
- **Question Complexity**: Simple, specific questions yield better results

## 🔄 Updating and Development

To switch back to the original RAG system:
```powershell
git checkout main
```

To continue development on resume features:
```powershell
git checkout resume_query
# Make your changes
git add .
git commit -m "Enhanced resume analysis features"
git push origin resume_query
```

---

**Built with**: FastAPI, Ollama, Qdrant, PyPDF2, python-docx, BeautifulSoup
**Compatible with**: Windows 10/11, PowerShell 5.1+