#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app

if __name__ == "__main__":
    import uvicorn
    print("Starting FastAPI RAG server on http://localhost:8002")
    print("Health endpoint: http://localhost:8002/health")
    print("Chat endpoint: http://localhost:8002/chat")
    print("API docs: http://localhost:8002/docs")
    uvicorn.run(app, host="127.0.0.1", port=8002, log_level="info")