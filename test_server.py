"""
Minimal test server to debug FastAPI issues
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Test Server", version="1.0.0")

class TestRequest(BaseModel):
    message: str

@app.get("/")
def root():
    return {"message": "Test server is working"}

@app.get("/health")
def health():
    return {"ok": True, "service": "Test Server"}

@app.post("/test")
def test_endpoint(request: TestRequest):
    return {"response": f"Received: {request.message}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8003, log_level="info")