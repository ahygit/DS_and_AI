#!/usr/bin/env python3
import sys
import os
import time
import requests
import json

# Add the current directory to Python path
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
        chat_data = {"question": "What is this lab about?"}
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
            for i, citation in enumerate(result['citations'][:2]):  # Show first 2
                print(f"     Citation {i+1}: {citation.get('doc_id')} (score: {citation.get('score', 0):.3f})")
    except Exception as e:
        print(f"   ❌ Chat test failed: {e}")
        return False
    
    print("\n✅ All tests completed successfully!")
    return True

if __name__ == "__main__":
    # Start server in background
    import threading
    import uvicorn
    
    def run_server():
        uvicorn.run(app, host="127.0.0.1", port=8001, log_level="warning")
    
    print("🚀 Starting FastAPI server...")
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # Wait for server to start
    time.sleep(3)
    
    # Run tests
    test_api()
    
    print("\n🌐 Server is running at: http://localhost:8001")
    print("📚 API Documentation: http://localhost:8001/docs")
    print("Press Ctrl+C to stop")