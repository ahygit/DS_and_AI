"""
Simplified debug version of the main app
"""
import os
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Resume Analyzer Debug", version="1.0.0")

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

@app.get("/health")
def health():
    return {"ok": True, "service": "Resume Analyzer Debug", "status": "working"}

@app.get("/test")
def test():
    return {"message": "This is a test endpoint", "working": True}

if __name__ == "__main__":
    import uvicorn
    print("Starting debug server on http://localhost:8004")
    uvicorn.run(app, host="127.0.0.1", port=8004, log_level="info")