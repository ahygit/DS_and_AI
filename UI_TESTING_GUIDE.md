# Interactive UI Testing Guide - LLMOps RAG Lab

> **Based on**: Muhammad Salahuddin's ["LLMOps Hands-on Guide"](https://www.linkedin.com/pulse/llmops-handon-guide-muhammad-salahuddin-jetlc/?trackingId=iCaTKdGxRLu82UBkFk%2Bm4Q%3D%3D) - This UI testing guide extends the original work with browser-based testing capabilities for Windows/PowerShell environments.
>
> **UI Development**: Interactive testing interfaces and comprehensive documentation created with GitHub Copilot assistance for enhanced user experience and debugging support.

This guide shows you how to test your RAG (Retrieval-Augmented Generation) system using the interactive web browser interface provided by FastAPI.

## 🌐 Quick Start - Browser Testing

### Step 1: Start the Server

```powershell
# Navigate to project directory
cd llmops-lab

# Start the FastAPI server
python run_server.py
```

You should see:
```
Starting FastAPI RAG server on http://localhost:8002
Health endpoint: http://localhost:8002/health
Chat endpoint: http://localhost:8002/chat
API docs: http://localhost:8002/docs
INFO:     Uvicorn running on http://127.0.0.1:8002
```

### Step 2: Open Interactive Interfaces

You now have **three ways** to test your RAG system in the browser:

#### **🎯 Option 1: Custom Interactive UI (Recommended for beginners)**
**http://localhost:8002/ui**
- Custom-built testing interface
- Easy question buttons
- Real-time health checking
- Formatted responses with citations

#### **📚 Option 2: FastAPI Swagger Documentation**
**http://localhost:8002/docs**
- Full API documentation
- Try-it-out functionality
- Technical details and schemas

#### **📖 Option 3: ReDoc Documentation**
**http://localhost:8002/redoc**
- Alternative documentation format
- Better for reading and understanding

**Quick open all interfaces:**
```powershell
# Open all testing interfaces at once
powershell -ExecutionPolicy Bypass -File open_ui.ps1
```

**Or open individually:**
```powershell
# Custom UI
Start-Process "http://localhost:8002/ui"

# FastAPI Docs
Start-Process "http://localhost:8002/docs"

# ReDoc
Start-Process "http://localhost:8002/redoc"
```

## 📱 Using the Interactive Interface

### 🔍 **Test 1: Health Check**

1. **Find the `/health` endpoint** in the browser interface
2. **Click on `GET /health`** to expand it
3. **Click "Try it out"** button
4. **Click "Execute"** button
5. **Expected Response:**
   ```json
   {
     "ok": true
   }
   ```
   - Status Code: `200`
   - Response shows server is healthy

### 💬 **Test 2: RAG Chat Endpoint**

1. **Find the `/chat` endpoint** in the browser interface
2. **Click on `POST /chat`** to expand it
3. **Click "Try it out"** button
4. **Modify the request body** - replace the example with your question:
   ```json
   {
     "question": "What does this project do?"
   }
   ```
5. **Click "Execute"** button
6. **Expected Response:**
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

## 🧪 Test Questions to Try

Copy and paste these questions into the chat endpoint:

### Basic Functionality Tests
```json
{"question": "What does this project do?"}
```

```json
{"question": "What is this lab about?"}
```

```json
{"question": "How does RAG work?"}
```

### Technical Questions
```json
{"question": "What is Qdrant?"}
```

```json
{"question": "What is Ollama?"}
```

```json
{"question": "Explain the architecture of this system"}
```

### Edge Cases
```json
{"question": "What is the meaning of life?"}
```

```json
{"question": "How do I cook pasta?"}
```

```json
{"question": ""}
```

## 📊 Understanding the Response

### **Successful Response Structure:**
```json
{
  "answer": "Generated text response from the LLM",
  "citations": [
    {
      "doc_id": "document_identifier",
      "score": 0.575
    }
  ]
}
```

### **Response Components:**
- **`answer`**: The generated response from the LLM using retrieved context
- **`citations`**: Array of relevant document chunks found in the vector database
- **`doc_id`**: Identifier of the source document (e.g., "readme.txt#1")
- **`score`**: Similarity score (0.0 to 1.0, higher = more relevant)

### **What Happens Behind the Scenes:**
1. 🔤 **Text Embedding**: Your question is converted to a vector using `nomic-embed-text`
2. 🔍 **Vector Search**: Qdrant finds similar document chunks based on embedding similarity
3. 📝 **Context Building**: Retrieved documents are formatted as context
4. 🤖 **LLM Generation**: `llama3.2:1b-instruct-q4_0` generates an answer using the context
5. 📋 **Response**: Answer and citations are returned

## 🎨 Browser Interface Features

### **FastAPI Swagger UI Features:**
- ✅ **Interactive Testing**: Click to test endpoints directly
- ✅ **Request/Response Examples**: See exactly what data is sent/received
- ✅ **Schema Documentation**: View data models and field descriptions
- ✅ **Response Codes**: See HTTP status codes and meanings
- ✅ **curl Commands**: Get equivalent curl commands for each request

### **Additional Interface Options:**

#### **Alternative Documentation (ReDoc)**
http://localhost:8002/redoc
- More readable, documentation-focused interface
- Better for understanding API structure

#### **Raw JSON Endpoints**
- Health: http://localhost:8002/health
- Direct API access without interface

## 🔧 Troubleshooting Browser Testing

### **Common Issues:**

#### **1. "Unable to connect" Error**
```
The webpage isn't available
```
**Solutions:**
```powershell
# Check if server is running
netstat -ano | findstr :8002

# Restart server if needed
python run_server.py
```

#### **2. "Internal Server Error" (500)**
**Check terminal for errors:**
- Memory issues with LLM model
- Qdrant connection problems
- Missing environment variables

**Solutions:**
```powershell
# Restart Qdrant
docker restart qdrant-vector-db

# Check Ollama is running
ollama list

# Verify environment
Get-Content .env
```

#### **3. Empty or Invalid Responses**
**Check:**
- Is Qdrant running with data?
- Are models pulled in Ollama?
- Is the embedding model working?

**Test embedding directly:**
```powershell
$embeddingTest = Invoke-RestMethod -Uri "http://localhost:11434/v1/embeddings" -Method POST -ContentType "application/json" -Body '{"model":"nomic-embed-text","input":"test"}'
$embeddingTest.data[0].embedding.Length
```

## 📝 Testing Checklist

Before reporting issues, verify:

- [ ] ✅ **Server Started**: FastAPI server running on port 8002
- [ ] ✅ **Qdrant Running**: Docker container active and responsive
- [ ] ✅ **Ollama Active**: Models loaded and API responding
- [ ] ✅ **Data Ingested**: Vector database contains document embeddings
- [ ] ✅ **Health Check**: `/health` endpoint returns `{"ok": true}`
- [ ] ✅ **Browser Access**: Can access http://localhost:8002/docs
- [ ] ✅ **Chat Endpoint**: Can submit questions and get responses

## 🚀 Advanced Testing

### **Load Testing with Multiple Questions**
Open multiple browser tabs and test different questions simultaneously.

### **Response Time Analysis**
Use browser developer tools (F12) to measure:
- Request duration
- Response size
- Network timing

### **Comparing Responses**
Test the same question multiple times to see:
- Consistency of responses
- Variation in citations
- Performance differences

## 🔗 Related Documentation

- **Main Setup Guide**: [README.md](README.md)
- **PowerShell Commands**: [POWERSHELL_COMMANDS.md](POWERSHELL_COMMANDS.md)
- **VS Code Testing**: [api_tests.http](api_tests.http)

## 🎯 Success Criteria

Your RAG system is working correctly if:

1. ✅ **Health endpoint** returns `200 OK` with `{"ok": true}`
2. ✅ **Chat endpoint** accepts questions and returns structured responses
3. ✅ **Citations** are included with document references and similarity scores
4. ✅ **Responses** are contextually relevant to your questions
5. ✅ **Performance** is reasonable (responses within 10-30 seconds)

---

## 🎉 Congratulations!

You now have a fully functional RAG system with an interactive web interface! Use this browser-based testing to:

- **Demonstrate** the system to others
- **Experiment** with different questions
- **Understand** how RAG retrieval and generation works
- **Debug** issues with real-time feedback

**Happy Testing!** 🚀